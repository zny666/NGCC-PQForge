import hashlib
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
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PATH"] = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin:/opt/homebrew/bin:" + os.environ["PATH"]
budget.install()

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(p, d):
    Path(p).write_text(json.dumps(d, indent=2) + "\n")

def run(name, argv, cwd=None, allowed=(0,)):
    argv = list(map(str, argv))
    save(LANE / (name + ".command.json"), {"argv": argv, "cwd": str(cwd or LANE)})
    start = time.monotonic()
    with (LANE / (name + ".log")).open("x") as log:
        try:
            r = budget.run(argv, cwd=cwd or LANE, stdout=log, stderr=subprocess.STDOUT)
        except OSError as error:
            save(LANE / (name + ".exit.json"), {"exit": None, "launch_error": str(error)})
            raise
    save(LANE / (name + ".exit.json"), {"exit": r.returncode, "seconds": time.monotonic()-start})
    print(name, r.returncode, flush=True)
    if r.returncode not in allowed:
        raise RuntimeError(name)

def lib(side):
    if side == "installed":
        return LANE / "installed/prefix/lib/pqforge/modules/sign-31/lib/libTSUOV_128.so"
    return LANE / "candidate/build/modules/sign-31/lib/libTSUOV_128.so"

def ref(side):
    return LANE / side / "project/vendor/ngcc/sign-31/Implementations/Digital_Signature-TSUOV-x86-Reference_Implementation/API_PKC/Implementations/Reference_Implementation/TSUOV_128"

action = sys.argv[1]
if action == "prepare":
    run("head", ["git", "rev-parse", "HEAD"], REPO)
    assert (LANE/"head.log").read_text().strip() == HEAD
    run("archive", ["git", "archive", "--format=tar", "-o", LANE/"head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE/side/"project"
        root.mkdir(parents=True)
        run("extract-"+side, ["tar", "-xf", LANE/"head.tar", "-C", root])
    for name in ("contract.md", "baseline.json", "assignments.json"):
        shutil.copy2(Path("/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r06")/name, LANE/name)
    save(LANE/"selection.json", {"schema":1, "candidates":[{"id":"sign-31", "parameters":["TSUOV_128"], "backends":["reference"]}]})
    save(LANE/"checkpoint.json", {"head":HEAD,"candidate":"sign-31","parameter":"TSUOV_128",
         "approach":"four unsigned byte dot products, retain existing uint32 sums and C modulo",
         "actual_keygen_calls":61*(64*4+4*4), "padded_length":64,
         "phi":"unchanged; exact in-place and sequential partial overlap retained",
         "formal_sequences_planned":1,"jobs":1,"maththreads":1})
elif action == "reference":
    root = LANE/"installed/project"
    build = LANE/"installed/cmake"
    run("configure-r2", ["cmake","-S",root,"-B",build,"-DCMAKE_BUILD_TYPE=Release",
        "-DCMAKE_C_FLAGS_RELEASE=-O2 -DNDEBUG","-DCMAKE_CXX_FLAGS_RELEASE=-O2 -DNDEBUG",
        "-DPython3_EXECUTABLE=/opt/homebrew/bin/python3.12",
        "-DPQFORGE_SELECTION="+str(LANE/"selection.json"),"-DPQFORGE_PROVIDER=OFF",
        "-DPQFORGE_FROST=OFF","-DBUILD_TESTING=OFF",
        "-DCMAKE_INSTALL_PREFIX="+str(LANE/"installed/prefix")])
    run("reference-build",["cmake","--build",build,"--parallel","1"])
    run("reference-install",["cmake","--install",build])
    built = build/"modules/sign-31/lib/libTSUOV_128.so"
    assert sha(built)==sha(lib("installed"))
    shutil.copy2(build/"pqforge-ngcc", LANE/"timing-runner")
    shutil.copytree(root/"tools",LANE/"timing-source/tools")
    shutil.copytree(root/"src/core",LANE/"timing-source/core")
elif action == "reference-receipt":
    root = LANE/"installed/project"
    build = LANE/"installed/cmake"
    built = build/"modules/sign-31/lib/libTSUOV_128.so"
    assert sha(built)==sha(lib("installed"))
    core = build/"lib/libpqforge.0.2.0.dylib"
    save(LANE/"runner-freeze.json", {"runner":sha(LANE/"timing-runner"),
        "source":sha(root/"tools/ngcc_runner.c"),"schedule":"original-48-byte-sample-index-v1",
        "message_bytes":56,"samples":30,"paired_batches":3,
        "libpqforge":str(core),"libpqforge_sha256":sha(core)})
    save(LANE/"install-receipt.json",{"built":str(built),"installed":str(lib("installed")),"sha256":sha(built),"exact":True})
elif action == "candidate":
    root=LANE/"candidate/project"
    sys.path.insert(0,str(root/"tools"))
    import arm_optimization as arm
    arm.build("sign-31",["TSUOV_128"],LANE/"candidate/work",LANE/"candidate/build",jobs=1)
elif action == "stage":
    shutil.copy2(ref("candidate")/"tsuov_core.c",
        LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_128/tsuov_core.c")
    for p in ref("candidate").glob("*.h"):
        shutil.copy2(p,LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_128"/p.name)
elif action == "compile":
    api=LANE/"installed/project/vendor/ngcc/api"
    run("kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",LANE/"ngcc_kat"])
    run("api-compile",["clang","-O2","-std=gnu11","-I"+str(api),LANE/"api-parity.c","-o",LANE/"api-parity"])
    for suffix, flags in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run("oracle"+suffix+"-compile",["clang","-O2",*flags,LANE/"oracle.c",
            LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31/asm/dot4.S","-o",LANE/("oracle"+suffix)])
elif action == "correctness":
    run("oracle",[LANE/"oracle"])
    run("oracle-sanitized",[LANE/"oracle-sanitized"])
    run("api-parity",[LANE/"api-parity",lib("installed"),lib("candidate")])
    for side in ("installed","candidate"):
        folder=LANE/("kat-"+side)
        folder.mkdir()
        run("kat-"+side,[LANE/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib(side)],allowed=(0,2))
    a=LANE/"kat-installed/KAT_SIG_TSUOV_128.txt"
    b=LANE/"kat-candidate/KAT_SIG_TSUOV_128.txt"
    assert a.read_bytes()==b.read_bytes()
    assert a.read_text().count("Count = ")==100
    save(LANE/"correctness.json",{"generated_kat_records_per_side":100,"full_file_exact":True,
         "kat_sha256":sha(a),"official_vectors":"see KAT logs; do not infer from generated parity",
         "direct_api":"see api-parity.log","arithmetic":"see oracle logs",
         "sanitizer_scope":"oracle C harness ASan/UBSan; assembly uninstrumented; no API library sanitizer claim"})
elif action == "formal":
    assert sha(LANE/"timing-runner")==json.loads((LANE/"runner-freeze.json").read_text())["runner"]
    for batch in range(3):
        checks={}
        for side in (("installed","candidate") if batch%2==0 else ("candidate","installed")):
            name=f"formal-{side}-{batch}"
            raw=LANE/(name+".json")
            run(name,[LANE/"timing-runner","speed-cpu",lib(side),"30",raw,"56"])
            d=json.loads(raw.read_text())
            assert d["samples"]==30
            checks[side]=d["public_case_fnv1a64"]
        assert checks["installed"]==checks["candidate"]
elif action == "abi":
    for side in ("installed","candidate"):
        run("exports-"+side,["nm","-gU",lib(side)])
        run("dependencies-"+side,["otool","-L",lib(side)])
    run("disassembly",["otool","-tvV",lib("candidate")])
    run("compiler",["clang","--version"])
    run("sdk",["xcrun","--show-sdk-path"])
    run("sdk-version",["xcrun","--show-sdk-version"])
    run("host",["sysctl","hw.model","hw.ncpu","machdep.cpu.brand_string"])
    run("runner-dependencies",["otool","-L",LANE/"timing-runner"])
    run("os",["sw_vers"])
elif action == "dependencies":
    run("os",["sw_vers"])
    index=[]
    for side,log,cwd in (
        ("installed",LANE/"installed/cmake/ngcc-reports/sign-31.build.log",LANE/"installed/cmake/ngcc-work/sign-31"),
        ("candidate",LANE/"candidate/build/sign-31.build.log",LANE/"candidate/work/sign-31")):
        for i,line in enumerate(log.read_text().splitlines()):
            if not line.startswith("clang ") or " -c " not in line:
                continue
            args=shlex.split(line); clean=[]; j=0
            while j<len(args):
                if args[j]=="-o": j+=2; continue
                if args[j]=="-c": j+=1; continue
                clean.append(args[j]); j+=1
            name=f"dependency-{side}-{i}"
            run(name,[*clean,"-M","-MT","proof"],cwd)
            index.append({"name":name,"cwd":str(cwd),"original_argv":args})
    for name in ("api-compile","kat-compile","oracle-compile"):
        args=json.loads((LANE/(name+".command.json")).read_text())["argv"]
        i=args.index("-o"); args=args[:i]+args[i+2:]
        dep="dependency-"+name
        run(dep,[*args,"-M","-MT","proof"])
        index.append({"name":dep,"cwd":str(LANE),"original_argv":args})
    save(LANE/"dependency-index.json",index)
elif action == "seal":
    run("seal",[sys.executable,"-B",LANE/"seal.py"])
elif action == "seal-r2":
    run("seal-r2",[sys.executable,"-B",LANE/"seal.py"])
elif action == "patch-check":
    root=LANE/"patch-replay"
    root.mkdir()
    run("patch-check",["git","apply","--check",LANE/"promotion.patch"],root)
    run("patch-replay",["git","apply",LANE/"promotion.patch"],root)
    original=LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31"
    for p in original.rglob("*"):
        if p.is_file():
            assert p.read_bytes()==(root/p.relative_to(LANE/"candidate/project")).read_bytes()
    save(LANE/"patch-replay.json",{"exact_bytes":True,"patch_sha256":sha(LANE/"promotion.patch"),
         "files":{str(p.relative_to(LANE/"candidate/project")):sha(p) for p in original.rglob("*") if p.is_file()}})
elif action == "dependency-reference":
    receipt=json.loads((LANE/"installed/cmake/ngcc-reports/build.json").read_text())
    cwd=LANE/"installed/cmake/ngcc-work/sign-31"
    argv=["make","-n","-B","-k","-j1","lib/libTSUOV_128.so",
          "NGCC_CFLAGS="+receipt["cflags"],"NGCC_CXXFLAGS="+receipt["cxxflags"],
          "CC=clang","CXX=clang++","NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
          "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"]
    run("reference-dry-commands",argv,cwd)
    index=json.loads((LANE/"dependency-index.json").read_text())
    for i,line in enumerate((LANE/"reference-dry-commands.log").read_text().splitlines()):
        if not line.startswith("clang ") or " -c " not in line: continue
        args=shlex.split(line); clean=[]; j=0
        while j<len(args):
            if args[j]=="-o": j+=2; continue
            if args[j]=="-c": j+=1; continue
            clean.append(args[j]); j+=1
        name=f"dependency-reference-{i}"
        run(name,[*clean,"-M","-MT","proof"],cwd)
        index.append({"name":name,"cwd":str(cwd),"original_argv":args,
                      "provenance":"dry expansion of retained unchanged ordinary builder flags; not a new build"})
    assert len(index)>11
    save(LANE/"dependency-index.json",index)
elif action == "verify":
    run("verify",[sys.executable,"-B",LANE/"seal.py","--verify"])
else:
    raise ValueError(action)
