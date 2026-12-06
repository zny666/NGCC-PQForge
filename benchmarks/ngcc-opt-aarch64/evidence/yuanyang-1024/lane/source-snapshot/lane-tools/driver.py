"""Frozen yuanyang-1024 lane, sharing the existing four-worker admission."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import time

L = Path(__file__).resolve().parent
R = Path("/Users/bytedance/dev/PQForge")
S = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
HEAD = "4b3a7cd11303037397425bde4b4fe79fd4db4ef2"
PY = "/opt/homebrew/bin/python3.12"
CM = "/Users/bytedance/Library/Caches/trae-xmpk-pptx-qa/lib/python3.12/site-packages/cmake/data/bin/cmake"
sys.path.insert(0, str(S / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
counter = 0


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(argv, name, cwd=L, computing=False, accepted=(0,)):
    argv = list(map(str, argv))
    execution = [PY, "-B", str(S / "run_four_native.py"), *argv] if computing else argv
    save(L / (name + ".command.json"), {"argv": argv, "execution_argv": execution,
         "cwd": str(cwd), "jobs": 1, "math_threads": 1, "shared_budget": str(budget.BUDGET)})
    started = time.monotonic()
    with (L / (name + ".stdout")).open("xb") as out, (L / (name + ".stderr")).open("xb") as err:
        try:
            p = budget.run(execution, cwd=cwd, stdout=out, stderr=err)
        except OSError as error:
            err.write(str(error).encode())
            save(L / (name + ".exit.json"), {"exit": 127, "launch_error": str(error)})
            raise
    save(L / (name + ".exit.json"), {"exit": p.returncode, "elapsed_s": time.monotonic() - started})
    print(name, p.returncode, flush=True)
    if p.returncode not in accepted:
        raise RuntimeError(name)
    return p


def lib(side):
    if side == "installed":
        return L / "installed/prefix/lib/pqforge/modules/kem-40/lib/libyuanyang-1024.so"
    return L / "candidate/build/modules/kem-40/lib/libyuanyang-1024.so"


def ref(side):
    return L / side / "project/vendor/ngcc/kem-40/Implementations/Reference_Implementation/yuanyang-1024"


def overlay():
    return L / "candidate/project/vendor/ngcc-opt-aarch64/kem-40"


def tool(script, args, name, cwd=L):
    return run([PY, "-B", L / "driver.py", "tool", script, *args], name, cwd=cwd)


def main():
    global counter
    action = sys.argv[1]
    if action == "setup":
        for name in ("baseline.json", "contract.md", "assignments.json"):
            shutil.copy2(S / "breadth-r08" / name, L / name)
        shutil.copy2(S / "breadth-r06/contract.md", L / "contract-r06.md")
        assert json.loads((L / "baseline.json").read_text())["head"] == HEAD
        save(L / "checkpoint.json", {"phase": "frozen-preflight", "head": HEAD,
             "id": "kem-40", "parameter": "yuanyang-1024", "metadata_alias": "YuanYang-KEM",
             "approach_limit": 2, "formal_campaigns_completed": 0, "repository_modified": False})
        run(["git", "-C", R, "archive", "--format=tar", "--output=" + str(L / "frozen.tar"), HEAD], "archive")
        for side in ("installed", "candidate"):
            root = L / side / "project"
            root.mkdir(parents=True)
            run(["tar", "-xf", L / "frozen.tar", "-C", root], "extract-" + side)
        assert overlay().exists()
        save(L / "selection.json", {"schema": 1, "candidates": [
            {"id": "kem-40", "parameters": ["yuanyang-1024"], "backends": ["reference"]}]})
        prior = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/yuanyang512-breadth-r06")
        shutil.copytree(prior / "timing-source", L / "timing-source")
        shutil.copytree(prior / "runner-provenance", L / "runner-provenance")
        shutil.copy2(prior / "timing-runner", L / "timing-runner")
        (L / "parent-tools").mkdir()
        for path in (S / "breadth-r03/parent_kem_api.py", S / "breadth-r03/review_samples.py",
                     S / "four-worker-budget/budget.py", S / "four-worker-budget/sitecustomize.py",
                     S / "run_four_native.py"):
            shutil.copy2(path, L / "parent-tools" / path.name)
        save(L / "runner-freeze.json", {"sha256": sha(L / "timing-runner"),
             "source": "runner-provenance/build.json", "samples": 30, "paired_batches": 3,
             "message_bytes": 56, "seed_schedule": "original-48-byte-sample-index-v1"})
    elif action in ("reference", "install"):
        root = L / "installed/project"
        if action == "reference":
            tool(root / "tools/build_ngcc.py", ["--source", root / "vendor/ngcc",
             "--output", L / "installed/build", "--selection", L / "selection.json",
             "--work-dir", L / "installed/work", "--module-output", L / "installed/build/modules",
             "--workers", "1", "--jobs", "1", "--rebuild"], "build-installed", root)
        run([CM, "-S", root, "-B", L / "installed/cmake",
             "-DCMAKE_BUILD_TYPE=Release", "-DCMAKE_C_FLAGS=-O2", "-DCMAKE_CXX_FLAGS=-O2",
             "-DPython3_EXECUTABLE=" + PY,
             "-DPQFORGE_SELECTION=" + str(L / "selection.json"),
             "-DCMAKE_INSTALL_PREFIX=" + str(L / "installed/prefix"),
             "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF"], "cmake-configure-r1")
        run([CM, "--build", L / "installed/cmake", "-j1"], "cmake-build")
        run([CM, "--install", L / "installed/cmake"], "cmake-install")
        assert sha(lib("installed")) == sha(L / "installed/build/modules/kem-40/lib/libyuanyang-1024.so")
        save(L / "install-receipt.json", {"installed_path": str(lib("installed")),
             "sha256": sha(lib("installed")), "ordinary_builder_exact_equal": True})
    elif action == "candidate":
        root = L / "candidate/project"
        tool(root / "tools/arm_optimization.py", ["build", "--id", "kem-40",
             "--parameter", "yuanyang-1024", "--work", L / "candidate/work",
             "--output", L / "candidate/build", "--jobs", "1"], "build-candidate", root)
    elif action == "tool":
        script = Path(sys.argv[2])
        prefix = "tool-" + script.stem + "-"
        def audited(argv, *args, **kw):
            global counter
            name = prefix + str(counter)
            counter += 1
            assert not args and not kw.get("shell")
            cwd = kw.pop("cwd", Path.cwd())
            destination = kw.pop("stdout", None)
            error_destination = kw.pop("stderr", None)
            check = kw.pop("check", False)
            text = kw.pop("text", False)
            save(L / (name + ".command.json"), {"argv": list(map(str, argv)), "cwd": str(cwd)})
            with (L / (name + ".stdout")).open("xb") as out, (L / (name + ".stderr")).open("xb") as err:
                p = budget.run(argv, cwd=cwd, stdout=out, stderr=err, **kw)
            save(L / (name + ".exit.json"), {"exit": p.returncode})
            output = (L / (name + ".stdout")).read_bytes()
            errors = (L / (name + ".stderr")).read_bytes()
            if destination not in (None, subprocess.PIPE):
                destination.write((output + (errors if error_destination == subprocess.STDOUT else b"")).decode())
                destination.flush()
            elif destination is None:
                sys.stdout.buffer.write(output)
            if error_destination is None:
                sys.stderr.buffer.write(errors)
            result = subprocess.CompletedProcess(argv, p.returncode, output.decode() if text else output,
                                                  errors.decode() if text else errors)
            if check:
                result.check_returncode()
            return result
        def checked(argv, **kw):
            return audited(argv, stdout=subprocess.PIPE, check=True, **kw).stdout
        subprocess.run, subprocess.check_output = audited, checked
        sys.path.insert(0, str(script.parent))
        sys.argv = [str(script), *sys.argv[3:]]
        runpy.run_path(str(script), run_name="__main__")
    elif action == "formal":
        for batch in range(3):
            for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
                tag = f"formal-{side}-{batch}"
                run([L / "timing-runner", "speed-cpu", lib(side), "30", L / (tag + ".json"), "56"], tag)
    elif action == "command":
        run(sys.argv[3:], sys.argv[2])
    elif action == "compute":
        run(sys.argv[3:], sys.argv[2], computing=True)
    else:
        raise ValueError(action)


if __name__ == "__main__":
    main()
