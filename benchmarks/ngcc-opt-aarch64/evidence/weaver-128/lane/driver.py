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
HEAD = "bd54c62f9d3e8eed481ceee80d114abef4a7d232"
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")
import budget

def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run(name, argv, cwd=None, allowed=(0,), computing=False):
    argv = list(map(str, argv))
    save(LANE / (name + ".command.json"), {"argv": argv, "cwd": str(cwd or LANE)})
    start = time.monotonic()
    with (LANE / (name + ".log")).open("x") as log:
        rc = (budget.native_run if computing else budget.run)(
            argv, cwd=cwd or LANE, stdout=log, stderr=subprocess.STDOUT).returncode
    save(LANE / (name + ".exit.json"), {"exit": rc, "seconds": time.monotonic() - start})
    print(name, rc, flush=True)
    if rc not in allowed:
        raise RuntimeError(name)

def lib(side):
    return LANE / side / "build/modules/kem-39/lib/libWeaverKEM-128.so"

def build(side):
    root = LANE / side / "project"
    sys.path.insert(0, str(root / "tools"))
    import arm_optimization as arm
    def checked(argv, **kwargs):
        return budget.run(argv, check=True, stdout=subprocess.PIPE, **kwargs).stdout
    arm.subprocess.check_output = checked
    arm.build("kem-39", ["WeaverKEM-128"], LANE / side / "work", LANE / side / "build", jobs=1)
    shutil.copy2(LANE / side / "work/kem-39/assembly.mk", LANE / side / "expanded-mapping.mk")

action = sys.argv[1]
if action == "prepare":
    run("archive", ["git", "archive", "--format=tar", "-o", LANE / "head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", LANE / "head.tar", "-C", root])
    frozen = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/greatwall128f-breadth-r02")
    shutil.copy2(frozen / "timing-runner", LANE / "timing-runner")
    shutil.copytree(frozen / "timing-source", LANE / "timing-source")
elif action == "build":
    side = sys.argv[2]
    save(LANE / ("build-"+side+".command.json"), {
        "argv": [sys.executable, "-B", str(LANE/"driver.py"), "build", side],
        "builder": str(LANE/side/"project/tools/arm_optimization.py"), "jobs": 1})
    with (LANE / ("build-"+side+".log")).open("x") as log:
        sys.stdout = sys.stderr = log
        try:
            build(side)
        except BaseException:
            save(LANE / ("build-"+side+".exit.json"), {"exit": 1})
            raise
    save(LANE / ("build-"+side+".exit.json"), {"exit": 0})
elif action == "compile":
    api = LANE / "installed/project/vendor/ngcc/api"
    ref = LANE / "installed/project/vendor/ngcc/kem-39/Implementations/Reference_Implementation/WeaverKEM-128"
    opt = LANE / "candidate/project/vendor/ngcc-opt-aarch64/kem-39"
    flags = ["-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing", "-march=armv8.4-a+crypto+sha3"]
    run("kat-compile", ["clang", *flags, "-I"+str(api), api/"ngcc_kat.c", api/"drng.c", "-o", LANE/"ngcc_kat"])
    run("api-compile", ["clang", *flags, "-I"+str(api), "-I"+str(ref),
        "-DWEAVER_MODE=1", "-I/opt/homebrew/opt/openssl@3/include", LANE/"api-parity.c",
        "-L/opt/homebrew/opt/openssl@3/lib", "-lcrypto", "-o", LANE/"api-parity"])
    for suffix, extra in (("", []), ("-sanitized", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
        run("oracle"+suffix+"-compile", ["clang", *flags, *extra, "-DWEAVER_MODE=1", "-I"+str(ref),
            LANE/"oracle.c", opt/"ntt128.c", ref/"reduce.c", "-o", LANE/("oracle"+suffix)])
elif action == "oracle":
    for suffix in ("", "-sanitized"):
        run("oracle"+suffix, [LANE/("oracle"+suffix)])
elif action == "api":
    run("api-parity", [LANE/"api-parity", lib("installed"), lib("candidate"), LANE/"api-cases.bin"])
elif action == "check":
    run("correctness-check", [sys.executable, "-B", LANE/"check.py"], computing=True)
elif action == "summary":
    run(sys.argv[2]+"-summary", [sys.executable, "-B", LANE/"summary.py", sys.argv[2]], computing=True)
elif action == "kat":
    side = sys.argv[2]
    run("kat-"+side, [LANE/"ngcc_kat", "--count", 100, "--timeout", 0,
        "--out-dir", LANE/("kat-"+side), lib(side)], allowed=(0, 2))
elif action in ("smoke", "formal"):
    batch = int(sys.argv[2])
    for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
        name = f"{action}-{side}-{batch}"
        run(name, [LANE/"timing-runner", "speed-cpu", lib(side), 5 if action == "smoke" else 30,
            LANE/(name+".json"), 56])
    a = json.loads((LANE/f"{action}-installed-{batch}.json").read_text())
    b = json.loads((LANE/f"{action}-candidate-{batch}.json").read_text())
    assert a["public_case_fnv1a64"] == b["public_case_fnv1a64"]
    print("paired public checksums PASS", flush=True)
elif action == "abi":
    for side in ("installed", "candidate"):
        run("exports-"+side, ["nm", "-gU", lib(side)])
        run("imports-"+side, ["nm", "-u", lib(side)])
        run("dependencies-"+side, ["otool", "-L", lib(side)])
        run("symbols-"+side, ["nm", lib(side)])
    run("dependencies-runner", ["otool", "-L", LANE/"timing-runner"])
    run("disassembly-candidate", ["otool", "-tvV", lib("candidate")])
elif action == "dependencies":
    for side in ("installed", "candidate"):
        rows = []
        cwd = LANE / side / "work/kem-39"
        lines = (LANE/side/"build/kem-39.build.log").read_text().splitlines()
        for line in lines:
            if not line.startswith("clang ") or " -c " not in line:
                continue
            argv = shlex.split(line)
            at = argv.index("-o")
            source = argv[-1]
            dep = [x for i, x in enumerate(argv) if x != "-c" and i not in (at, at + 1)]
            dep += ["-M", "-MT", "pqf_dependency"]
            name = f"deps-{side}-{len(rows):02d}"
            if (LANE/(name+".exit.json")).exists():
                assert json.loads((LANE/(name+".exit.json")).read_text())["exit"] == 0
                assert json.loads((LANE/(name+".command.json")).read_text())["argv"] == dep
            else:
                run(name, dep, cwd=cwd)
            text = (LANE/(name+".log")).read_text().replace("\\\n", "")
            files = shlex.split(text.split(":", 1)[1])
            rows.append({"source": source, "compile_argv": argv, "dependency_argv": dep,
                         "dependency_receipt": name,
                         "resolved_dependencies": sorted({str((cwd/p).resolve()) for p in files})})
        assert len(rows) == 18
        save(LANE/side/"source-dependencies.json", rows)
    run("compiler-version", ["clang", "--version"])
    run("compiler-path", ["xcrun", "--find", "clang"])
    run("cpu-model", ["sysctl", "-n", "machdep.cpu.brand_string"])
    run("dependencies-api-harness", ["otool", "-L", LANE/"api-parity"])
    run("dependencies-libcrypto", ["otool", "-L", "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"])
elif action == "finish":
    run("final-artifacts", [sys.executable, "-B", LANE/"finish.py"], computing=True)
