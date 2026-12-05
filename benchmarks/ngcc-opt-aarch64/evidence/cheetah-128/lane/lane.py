import importlib.util
import json
import os
from pathlib import Path
import shutil
import shlex
import subprocess
import sys

LANE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
HEAD = "bd54c62f9d3e8eed481ceee80d114abef4a7d232"
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")
import budget


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2) + "\n")


def run(name, argv, cwd=None, allowed=(0,), native=False):
    argv = list(map(str, argv))
    write(LANE / (name + ".command.json"), {"argv": argv, "cwd": str(cwd or LANE)})
    with (LANE / (name + ".log")).open("w") as log:
        rc = (budget.native_run if native else budget.run)(
            argv, cwd=cwd or LANE, stdout=log, stderr=subprocess.STDOUT).returncode
    write(LANE / (name + ".exit.json"), {"exit": rc})
    if rc not in allowed:
        raise RuntimeError(f"{name}: exit {rc}")


def prepare():
    run("archive", ["git", "archive", "--format=tar", "-o", LANE / "head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", LANE / "head.tar", "-C", root])
    frozen = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/greatwall128f-breadth-r02")
    shutil.copy2(frozen / "timing-runner", LANE / "timing-runner")
    shutil.copytree(frozen / "timing-source", LANE / "timing-source")


def build(side):
    root = LANE / side / "project"
    sys.path.insert(0, str(root / "tools"))
    spec = importlib.util.spec_from_file_location("ordinary_builder", root / "tools/arm_optimization.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    def checked(argv, **kwargs):
        return budget.run(argv, check=True, stdout=subprocess.PIPE, **kwargs).stdout
    module.subprocess.check_output = checked
    module.build("kem-09", ["Cheetah128"], LANE / side / "work", LANE / side / "build", jobs=1)


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "prepare":
        prepare()
    elif action == "build":
        side = sys.argv[2]
        write(LANE / ("build-"+side+".command.json"), {"builder": str(LANE/side/"project/tools/arm_optimization.py"), "id": "kem-09", "parameters": ["Cheetah128"], "jobs": 1})
        with (LANE / ("build-"+side+".log")).open("w") as log:
            sys.stdout = sys.stderr = log
            try:
                build(side)
            except BaseException:
                write(LANE / ("build-"+side+".exit.json"), {"exit": 1})
                raise
        write(LANE / ("build-"+side+".exit.json"), {"exit": 0})
    elif action == "kat-compile":
        api = LANE / "installed/project/vendor/ngcc/api"
        run(action, ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing", "-march=armv8.4-a+crypto+sha3", "-I"+str(api), api/"ngcc_kat.c", api/"drng.c", "-o", LANE/"ngcc_kat"])
    elif action == "kat":
        side = sys.argv[2]
        run("kat-"+side, [LANE/"ngcc_kat", "--count", "100", "--out-dir", LANE/("kat-"+side), LANE/side/"build/modules/kem-09/lib/libCheetah128.so"], allowed=(0,2))
    elif action in ("smoke", "formal"):
        kind, side, batch = sys.argv[1:4]
        name = f"{kind}-{side}-{batch}"
        run(name, [LANE/"timing-runner", "speed-cpu", LANE/side/"build/modules/kem-09/lib/libCheetah128.so", "10" if kind == "smoke" else "30", LANE/(name+".json"), "56"])
    elif action == "check":
        run("check", [sys.executable, "-B", LANE/"check.py"], native=True)
    elif action == "check-expanded":
        shutil.copy2(LANE/"correctness.json", LANE/"correctness-initial.json")
        run(action, [sys.executable, "-B", LANE/"check.py"], native=True)
    elif action == "kat-compare":
        run(action, ["cmp", LANE/"kat-installed/KAT_KEM_Cheetah128.txt", LANE/"kat-candidate/KAT_KEM_Cheetah128.txt"])
    elif action == "sanitizer":
        root = LANE/"candidate/project"
        ref = root/"vendor/ngcc/kem-09/Implementations/Reference_Implementation/Cheetah128"
        run("sanitizer-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing", "-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-I"+str(ref), LANE/"sanitizer.c", root/"vendor/ngcc-opt-aarch64/kem-09/glue/Cheetah128/poly.c", ref/"ntt.c", ref/"mod.c", "-o", LANE/"sanitizer"])
        run("sanitizer-run", [LANE/"sanitizer"])
    elif action == "dependencies":
        for side in ("installed", "candidate"):
            commands = []
            cwd = LANE/side/"work/kem-09"
            for line in (LANE/side/"build/kem-09.build.log").read_text().splitlines():
                if not line.startswith("clang ") or " -c -o " not in line:
                    continue
                cmd = shlex.split(line)
                idx = cmd.index("-c")
                source = cmd[-1]
                cmd = cmd[:idx]+["-M", "-MT", "proof"]+cmd[idx+3:]
                name = f"dependency-{side}-{len(commands)}"
                run(name, cmd, cwd)
                commands.append({"receipt":name, "source":source, "cwd":str(cwd)})
            write(LANE/("dependency-index-"+side+".json"), commands)
    elif action == "finish":
        run("finish", [sys.executable, "-B", LANE/"finish.py"], native=True)
    elif action == "seal":
        run("seal", [sys.executable, "-B", LANE/"seal.py"], native=True)
    elif action == "abi":
        for side in ("installed", "candidate"):
            lib = LANE/side/"build/modules/kem-09/lib/libCheetah128.so"
            for name, cmd in (("exports", ["nm", "-g", "-U"]), ("imports", ["nm", "-u"]), ("dependencies", ["otool", "-L"])):
                run(name+"-"+side, [*cmd, lib])
        run("dependencies-runner", ["otool", "-L", LANE/"timing-runner"])
        run("disassembly-candidate", ["otool", "-tvV", LANE/"candidate/build/modules/kem-09/lib/libCheetah128.so"])
