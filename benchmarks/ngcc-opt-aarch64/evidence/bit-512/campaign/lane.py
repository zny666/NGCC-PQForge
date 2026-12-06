import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import shlex
import subprocess
import sys
import time

LANE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
HEAD = "f6ebdf430fa4c7bae48007a681d2409fcaf92ade"
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
budget.install()
PY = "/opt/homebrew/bin/python3.12"
CMAKE = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(p, d):
    Path(p).write_text(json.dumps(d, indent=2) + "\n")

def run(name, argv, cwd=None, allowed=(0,), computing_python=False):
    argv = list(map(str, argv))
    save(LANE / (name + ".command.json"), {"argv": argv, "cwd": str(cwd or LANE)})
    start = time.monotonic()
    with (LANE / (name + ".log")).open("x") as log:
        r = (budget.native_run if computing_python else budget.run)(
            argv, cwd=cwd or LANE, stdout=log, stderr=subprocess.STDOUT)
    save(LANE / (name + ".exit.json"), {"exit": r.returncode, "seconds": time.monotonic()-start})
    print(name, r.returncode, flush=True)
    if r.returncode not in allowed:
        raise RuntimeError(name)

def lib(side):
    if side == "installed":
        return LANE / "installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-512.so"
    return LANE / "candidate/build/modules/sign-02/lib/libBiT-512.so"

def prepare():
    run("head", ["git", "rev-parse", HEAD], REPO)
    assert (LANE/"head.log").read_text().strip() == HEAD
    for f in ("contract.md", "baseline.json", "baseline.csv", "assignments.json"):
        shutil.copy2(Path("/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r11")/f, LANE/f)
    shutil.copy2("/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r06/contract.md", LANE/"parent-contract.md")
    run("archive", ["git", "archive", "--format=tar", "-o", LANE/"head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE/side/"project"
        root.mkdir(parents=True)
        run("extract-"+side, ["tar", "-xf", LANE/"head.tar", "-C", root])
    source = LANE/"candidate/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-512/ntt.c"
    glue = LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-02/glue"
    glue.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, glue/"ntt512.c")
    frozen = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bit128-breadth-r06/sealed")
    shutil.copy2(frozen/"libraries/timing-runner", LANE/"timing-runner")
    shutil.copytree(frozen/"source/timing-source", LANE/"timing-source")
    save(LANE/"runner-binding.json", {"binary_sha256": sha(LANE/"timing-runner"),
         "source": {str(p.relative_to(LANE/"timing-source")):sha(p)
                    for p in (LANE/"timing-source").rglob("*") if p.is_file()},
         "samples_per_batch":30, "paired_batches":3, "message_bytes":56,
         "seed_schedule":"original-48-byte-sample-index-v1"})
    save(LANE/"selection.json", {"schema":1, "candidates":[
         {"id":"sign-02","parameters":["BiT-512"],"backends":["reference"]}]})
    save(LANE/"checkpoint.json", {"state":"source-inspected", "head":HEAD,
         "candidate_id":"sign-02","parameter":"BiT-512","approaches":1,
         "kernel":"8-lane int32 forward/inverse butterfly; short stages retained C",
         "main_repo_modified":False, "formal_sequences_started":0})

def build_reference():
    root = LANE/"installed/project"
    build = LANE/"installed/build"
    run("reference-configure-r1", [CMAKE,"-S",root,"-B",build,
        "-DCMAKE_BUILD_TYPE=Release","-DCMAKE_C_FLAGS_RELEASE=-O2 -DNDEBUG",
        "-DPython3_EXECUTABLE="+PY, "-DOPENSSL_ROOT_DIR=/opt/homebrew/opt/openssl@3",
        "-DPQFORGE_SELECTION="+str(LANE/"selection.json"),"-DPQFORGE_FROST=OFF",
        "-DPQFORGE_PROVIDER=OFF","-DPQFORGE_SIMD=OFF","-DBUILD_TESTING=OFF",
        "-DCMAKE_INSTALL_PREFIX="+str(LANE/"installed/prefix")])
    run("reference-build", [CMAKE,"--build",build,"--parallel","1"])
    run("reference-install", [CMAKE,"--install",build])
    built = build/"modules/sign-02/lib/libBiT-512.so"
    assert sha(built) == sha(lib("installed"))
    save(LANE/"install-receipt.json", {"built":str(built),"installed":str(lib("installed")),
         "sha256":sha(built),"exact_installed_bytes":True})

def build_candidate():
    root = LANE/"candidate/project"
    sys.path.insert(0,str(root/"tools"))
    spec = importlib.util.spec_from_file_location("ordinary_arm",root/"tools/arm_optimization.py")
    arm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arm)
    def checked(argv, **kw):
        return budget.run(argv, check=True, stdout=subprocess.PIPE, **kw).stdout
    arm.subprocess.check_output = checked
    arm.build("sign-02",["BiT-512"],LANE/"candidate/work",LANE/"candidate/build",jobs=1)
    print("candidate-build",sha(lib("candidate")),flush=True)

def compile_tests():
    api = LANE/"installed/project/vendor/ngcc/api"
    ref = LANE/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-512"
    opt = LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-02"
    flags = ["-O2","-std=gnu11","-fwrapv","-fno-strict-aliasing"]
    run("kat-compile",["clang",*flags,"-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",LANE/"ngcc_kat"])
    run("api-compile",["clang",*flags,"-I"+str(ref),LANE/"api-parity.c","-o",LANE/"api-parity"])
    for tag, extra in (("plain",[]),("asan-ubsan",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run("oracle-compile-"+tag,["clang",*flags,*extra,"-I"+str(ref),LANE/"oracle.c",
            opt/"asm/butterfly512.S","-o",LANE/("oracle-"+tag)])

def correctness():
    for tag in ("plain","asan-ubsan"):
        run("oracle-"+tag,[LANE/("oracle-"+tag)])
    run("api-parity",[LANE/"api-parity",lib("installed"),lib("candidate"),LANE/"api-transcript.bin"])
    for side in ("installed","candidate"):
        folder = LANE/("kat-"+side)
        folder.mkdir()
        run("kat-"+side,[LANE/"ngcc_kat","--count","100","--timeout","0","--out-dir",folder,
            lib(side)],allowed=(0,2))
    a = LANE/"kat-installed/KAT_SIG_BiT-512.txt"
    b = LANE/"kat-candidate/KAT_SIG_BiT-512.txt"
    assert a.read_bytes() == b.read_bytes()
    assert a.read_text().count("Count = ") == 100
    save(LANE/"correctness.json",{"generated_kat_records_per_side":100,"full_file_exact":True,
         "kat_sha256":sha(a),"api_transcript_sha256":sha(LANE/"api-transcript.bin"),
         "official_vectors_compared":False,"api_log":"api-parity.log",
         "oracle_logs":["oracle-plain.log","oracle-asan-ubsan.log"],
         "sanitizer_scope":"C arithmetic oracle and test buffers instrumented; .S and installed/candidate shared libraries uninstrumented"})

def formal():
    assert (LANE/"correctness.json").exists()
    assert (LANE/"independent-checks.json").exists()
    marker = LANE/"formal-sequence-started.json"
    assert not marker.exists(), "one formal sequence only"
    save(marker, {"approach":1,"formal_sequence":1})
    binding = json.loads((LANE/"runner-binding.json").read_text())
    assert sha(LANE/"timing-runner") == binding["binary_sha256"]
    for batch in range(3):
        checks = {}
        for side in (("installed","candidate") if batch%2==0 else ("candidate","installed")):
            name = f"formal-{side}-{batch}"
            run(name,[LANE/"timing-runner","speed-cpu",lib(side),"30",LANE/(name+".json"),"56"])
            raw = json.loads((LANE/(name+".json")).read_text())
            assert raw["samples"] == 30
            checks[side] = raw["public_case_fnv1a64"]
        assert checks["installed"] == checks["candidate"]
    print("formal-sequence completed: 90 samples per side",flush=True)

def independent():
    run("independent-checks" if not (LANE/"formal-installed-0.json").exists() else "full-binding",
        [PY,"-B",LANE/"validate.py"],computing_python=True)

def sanitize_api():
    flags = "-fsanitize=address,undefined -fno-sanitize-recover=all"
    for side in ("installed","candidate"):
        old = LANE/side/("build/ngcc-work" if side=="installed" else "work")
        work = LANE/"sanitized"/side/"work"
        shutil.copytree(old,work,symlinks=True)
        report = json.loads((LANE/side/"build"/("ngcc-reports/build.json" if side=="installed" else "sign-02.build.json")).read_text())
        cflags = report["cflags" if side=="installed" else "compile_flags"]
        run("sanitized-build-"+side,["make","-f","Makefile" if side=="installed" else "assembly.mk",
            "-B","-j1","lib/libBiT-512.so","CC=clang","CXX=clang++",
            "NGCC_CFLAGS="+cflags+" "+flags,
            "NGCC_ASFLAGS=-O2 -fPIC -march=armv8.4-a+crypto+sha3",
            "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error "+flags,
            "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"],
            cwd=work/"sign-02")
    ref = LANE/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-512"
    run("sanitized-api-compile",["clang","-O2","-std=gnu11",*flags.split(),"-I"+str(ref),
        LANE/"api-parity.c","-o",LANE/"api-parity-sanitized"])
    run("sanitized-api-parity",[LANE/"api-parity-sanitized",
        LANE/"sanitized/installed/work/sign-02/lib/libBiT-512.so",
        LANE/"sanitized/candidate/work/sign-02/lib/libBiT-512.so",
        LANE/"api-transcript-sanitized.bin"])
    assert (LANE/"api-transcript.bin").read_bytes() == (LANE/"api-transcript-sanitized.bin").read_bytes()
    correctness = json.loads((LANE/"correctness.json").read_text())
    correctness["sanitizer_scope"] = ("ASan+UBSan: complete selected reference and candidate C sources, "
        "API harness and arithmetic oracle. Assembly and system libraries uninstrumented. "
        "12 complete API cases, 240 failures, 256 complete NTT comparisons repeated; transcript exact.")
    correctness["sanitized_api_transcript_sha256"] = sha(LANE/"api-transcript-sanitized.bin")
    save(LANE/"correctness.json",correctness)

def sanitize_resume():
    flags = "-fsanitize=address,undefined -fno-sanitize-recover=all"
    for side in ("installed","candidate"):
        work = LANE/"sanitized"/side/"work/sign-02"
        lines = (LANE/("sanitized-build-"+side+".log")).read_text().splitlines()
        command = next(shlex.split(line) for line in lines
                       if line.startswith("clang ") and line.endswith(" src/BiT-512/drng.c"))
        assert "-c" in command
        run("sanitized-drng-shift-exclusion-"+side,[*command,"-fno-sanitize=shift"],cwd=work)
        report = json.loads((LANE/side/"build"/("ngcc-reports/build.json" if side=="installed" else "sign-02.build.json")).read_text())
        cflags = report["cflags" if side=="installed" else "compile_flags"]
        run("sanitized-relink-"+side,["make","-f","Makefile" if side=="installed" else "assembly.mk",
            "-j1","lib/libBiT-512.so","CC=clang","CXX=clang++",
            "NGCC_CFLAGS="+cflags+" "+flags,
            "NGCC_ASFLAGS=-O2 -fPIC -march=armv8.4-a+crypto+sha3",
            "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error "+flags,
            "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"],cwd=work)
    run("sanitized-api-parity-r1",[LANE/"api-parity-sanitized",
        LANE/"sanitized/installed/work/sign-02/lib/libBiT-512.so",
        LANE/"sanitized/candidate/work/sign-02/lib/libBiT-512.so",
        LANE/"api-transcript-sanitized-r1.bin"])
    assert (LANE/"api-transcript.bin").read_bytes() == (LANE/"api-transcript-sanitized-r1.bin").read_bytes()
    correctness = json.loads((LANE/"correctness.json").read_text())
    correctness["sanitizer_scope"] = ("ASan+UBSan on complete selected C API and test harness; "
        "only drng.c compiled with -fno-sanitize=shift due to frozen reference shift-by-32 UB. "
        ".S/system libraries uninstrumented. All 12 cases, 240 failures, 256 full NTT comparisons completed.")
    correctness["sanitizer_baseline_diagnostic"] = {"source":"Reference_Implementation/BiT-512/drng.c",
        "line":90,"error":"shift exponent 32 is too large for 32-bit type 'unsigned int'",
        "initial_exit":-6,"log":"sanitized-api-parity.log","scope_exclusion":"shift checks only on drng.c"}
    correctness["sanitized_api_transcript_sha256"] = sha(LANE/"api-transcript-sanitized-r1.bin")
    save(LANE/"correctness.json",correctness)

def evidence():
    for name,argv in (
        ("clang-version",["clang","--version"]),
        ("clang-path",["xcrun","--find","clang"]),
        ("sdk-path",["xcrun","--show-sdk-path"]),
        ("sdk-version",["xcrun","--show-sdk-version"]),
        ("cmake-version",[CMAKE,"--version"]),
        ("python-version",[PY,"--version"]),
        ("os-version",["sw_vers"]),
        ("architecture",["uname","-m"]),
        ("cpu",["sysctl","hw.model","machdep.cpu.brand_string","hw.ncpu"]),
        ("runner-dependencies",["otool","-L",LANE/"timing-runner"]),
        ("runner-symbols",["nm","-gU",LANE/"timing-runner"]),
    ):
        run(name,argv)
    for side in ("installed","candidate"):
        run("exports-"+side,["nm","-gU",lib(side)])
        run("dependencies-"+side,["otool","-L",lib(side)])
        run("disassembly-"+side,["otool","-tvV",lib(side)])
    dependencies = {}
    selected = {}
    for side in ("installed","candidate"):
        log = LANE/side/"build"/("ngcc-reports/sign-02.build.log" if side=="installed" else "sign-02.build.log")
        work = LANE/side/("build/ngcc-work/sign-02" if side=="installed" else "work/sign-02")
        commands = []
        for line in log.read_text().splitlines():
            if not line.startswith("clang ") or " -c -o " not in line:
                continue
            argv = shlex.split(line)
            pos = argv.index("-c")
            assert argv[pos+1] == "-o"
            source = argv[pos+3]
            commands.append({"argv":argv,"cwd":str(work),"source":str((work/source).resolve())})
            selected[str((work/source).resolve())] = sha((work/source).resolve())
            dep = argv[:pos]+["-M",source]
            tag = f"dependency-{side}-{len(commands):02d}"
            run(tag,dep,cwd=work)
            text = (LANE/(tag+".log")).read_text().replace("\\\n","")
            paths = shlex.split(text.split(":",1)[1])
            for path in paths:
                p = (work/path).resolve()
                dependencies[str(p)] = sha(p)
        save(LANE/(side+"-compile-commands.json"),commands)
    save(LANE/"selected-source-manifest.json",selected)
    save(LANE/"dependency-manifest.json",dependencies)
    closure = LANE/"dependency-closure"
    for path,digest in dependencies.items():
        p = Path(path)
        if p.is_relative_to(LANE):
            continue
        dest = closure/str(p).lstrip("/")
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(p,dest)
        assert sha(dest)==digest
    tools = [Path((LANE/"clang-path.log").read_text().strip()),Path(CMAKE),Path(PY).resolve()]
    libraries = {}
    for filename in ("dependencies-installed.log","dependencies-candidate.log","runner-dependencies.log"):
        for line in (LANE/filename).read_text().splitlines()[1:]:
            path = line.strip().split(" (",1)[0]
            p = Path(path)
            if p.is_absolute():
                libraries[path] = {"resolved":str(p.resolve()),"exists_on_filesystem":p.is_file(),
                    "sha256":sha(p) if p.is_file() else None}
                if p.is_file():
                    dest = LANE/"external-libraries"/str(p).lstrip("/")
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copy2(p,dest)
    save(LANE/"tool-identities.json", {str(p):sha(p) for p in tools})
    save(LANE/"external-library-identities.json",libraries)

def reference_commands(resume=False):
    report = json.loads((LANE/"installed/build/ngcc-reports/build.json").read_text())
    work = LANE/"installed/build/ngcc-work/sign-02"
    argv = ["make","-n","-B","-j1","lib/libBiT-512.so","CC=clang","CXX=clang++",
        "NGCC_CFLAGS="+report["cflags"],"NGCC_CXXFLAGS="+report["cxxflags"],
        "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
        "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"]
    if not resume:
        run("reference-command-dryrun",argv,cwd=work)
    assert json.loads((LANE/"reference-command-dryrun.exit.json").read_text())["exit"] == 0
    selected = json.loads((LANE/"selected-source-manifest.json").read_text())
    dependencies = json.loads((LANE/"dependency-manifest.json").read_text())
    commands = []
    for line in (LANE/"reference-command-dryrun.log").read_text().splitlines():
        if not line.startswith("clang ") or " -c -o " not in line:
            continue
        argv = shlex.split(line)
        pos = argv.index("-c")
        source = argv[pos+3]
        p = (work/source).resolve()
        selected[str(p)] = sha(p)
        commands.append({"argv":argv,"cwd":str(work),"source":str(p),
            "origin":"ordinary installed Make dry-run; initial make output suppressed"})
        tag = f"dependency-installed-{len(commands):02d}"
        if not resume:
            run(tag,argv[:pos]+["-M",source],cwd=work)
        assert json.loads((LANE/(tag+".exit.json")).read_text())["exit"] == 0
        text = (LANE/(tag+".log")).read_text().replace("\\\n","")
        for path in shlex.split(text.split(":",1)[1]):
            p = (work/path).resolve()
            dependencies[str(p)] = sha(p)
    assert len(commands)==14
    save(LANE/"installed-compile-commands.json",commands)
    save(LANE/"selected-source-manifest.json",selected)
    save(LANE/"dependency-manifest.json",dependencies)

def provenance():
    import difflib
    tools = json.loads((LANE/"tool-identities.json").read_text())
    tool_dependencies = {}
    for number, path in enumerate(tools):
        tag = "tool-dependencies-"+str(number)
        run(tag,["otool","-L",path])
        for line in (LANE/(tag+".log")).read_text().splitlines()[1:]:
            name = line.strip().split(" (",1)[0]
            p = Path(name)
            if p.is_absolute():
                tool_dependencies[name] = {"resolved":str(p.resolve()),
                    "sha256":sha(p) if p.is_file() else None}
    run("linker-path",["xcrun","--find","ld"])
    run("linker-version",["ld","-v"])
    run("make-version",["make","--version"])
    run("make-path",["which","make"])
    for tag in ("linker-path","make-path"):
        path = Path((LANE/(tag+".log")).read_text().strip())
        tools[str(path)] = sha(path)
    sdk = Path((LANE/"sdk-path.log").read_text().strip())
    sdk_files = [sdk/"SDKSettings.json", sdk/"SDKSettings.plist", sdk/"usr/lib/libSystem.tbd"]
    sdk_hashes = {}
    for path in sdk_files:
        if path.is_file():
            sdk_hashes[str(path)] = sha(path)
            dest = LANE/"tool-closure"/str(path).lstrip("/")
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(path,dest)
    save(LANE/"sdk-identities.json",sdk_hashes)
    save(LANE/"tool-identities.json",tools)
    save(LANE/"tool-library-identities.json",tool_dependencies)
    opt = Path("vendor/ngcc-opt-aarch64/sign-02")
    patch = []
    for relative in (opt/"asm/butterfly512.S",opt/"glue/ntt512.c",opt/"implementation.json"):
        old = LANE/"installed/project"/relative
        new = LANE/"candidate/project"/relative
        patch.append(f"diff --git a/{relative} b/{relative}\n")
        if not old.exists():
            patch.append("new file mode 100644\n")
        patch.extend(difflib.unified_diff(old.read_text().splitlines(keepends=True) if old.exists() else [],
            new.read_text().splitlines(keepends=True),fromfile="a/"+str(relative) if old.exists() else "/dev/null",
            tofile="b/"+str(relative)))
    (LANE/"promotion.patch").write_text("".join(patch))
    run("patch-check",["git","apply","--check",LANE/"promotion.patch"],cwd=LANE/"installed/project")
    run("final-main-head",["git","rev-parse","HEAD"],cwd=REPO)
    preservation = {}
    for path in (LANE/"installed/project"/opt).rglob("*"):
        if path.is_file():
            relative = path.relative_to(LANE/"installed/project")
            assert sha(REPO/relative) == sha(path), relative
            preservation[str(relative)] = sha(path)
    save(LANE/"main-overlay-preservation.json",preservation)
    run("finalize-command",[PY,"-B",LANE/"finalize.py"],computing_python=True)

def seal_resume():
    run("finalize-command-r1",[PY,"-B",LANE/"finalize.py"],computing_python=True)

if __name__ == "__main__":
    action = sys.argv[1]
    {"prepare":prepare,"reference":build_reference,"candidate":build_candidate,
     "compile":compile_tests,"correctness":correctness,"formal":formal,
     "sanitize":sanitize_api,"sanitize-resume":sanitize_resume,"evidence":evidence,
     "reference-commands":reference_commands,"reference-resume":lambda: reference_commands(True),"independent":independent,
     "provenance":provenance,"seal-resume":seal_resume}[action]()
