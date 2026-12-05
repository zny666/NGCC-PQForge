"""Cache-only POLARLAC-Light frozen coordinator."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
import sys

L = Path(__file__).resolve().parent
R = Path("/Users/bytedance/dev/PQForge")
S = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
PY = "/opt/homebrew/bin/python3.12"
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
ID, PARAM = "kem-30", "POLARLAC-Light"
CMAKE = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"
sys.path.insert(0, str(S / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
counter = 0


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(name, argv, cwd=L, native=False, allowed=(0,)):
    argv = list(map(str, argv))
    admission = [PY, "-B", str(S / "run_four_native.py"), *argv] if native else argv
    assert not (L / (name + ".exit.json")).exists(), name
    save(L / (name + ".command.json"), {"argv": argv, "admission_argv": admission, "cwd": str(cwd)})
    with (L / (name + ".stdout")).open("wb") as out, (L / (name + ".stderr")).open("wb") as err:
        rc = budget.run(admission, cwd=cwd, stdout=out, stderr=err).returncode
    save(L / (name + ".exit.json"), {"exit": rc})
    print(name, rc, flush=True)
    if rc not in allowed:
        raise RuntimeError(f"{name}: {rc}")


def checked(argv, **kw):
    global counter
    name = f"probe-{os.getpid()}-{counter}"
    counter += 1
    run(name, argv, kw.get("cwd", L))
    data = (L / (name + ".stdout")).read_bytes()
    return data.decode() if kw.get("text") else data


def lib(side):
    prefix = "installed/prefix/lib/pqforge/modules" if side == "installed" else "candidate/build/modules"
    return L / prefix / ID / "lib" / f"lib{PARAM}.so"


def ref(side):
    return L / side / "project/vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86" / PARAM


def base():
    return L / "candidate/project/vendor/ngcc-opt-aarch64/kem-30"


def setup():
    baseline = json.loads((S / "breadth-r06/baseline.json").read_text())
    assert baseline["head"] == HEAD
    run("head-before", ["git", "rev-parse", "HEAD"], R)
    assert (L / "head-before.stdout").read_text().strip() == HEAD
    run("status-before", ["git", "status", "--porcelain=v1"], R)
    run("archive", ["git", "archive", "--format=tar", "-o", L / "head.tar", HEAD], R)
    for side in ("installed", "candidate"):
        root = L / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", L / "head.tar", "-C", root])
    assert not base().exists()
    shutil.copytree(L / "overlay", base())
    save(L / "installed/selection.json", {"schema": 1, "candidates": [
        {"id": ID, "parameters": [PARAM], "backends": ["reference"]}]})
    prior = L.parent / "zcdm512-breadth-r05"
    shutil.copytree(prior / "timing-source", L / "timing-source")
    shutil.copy2(prior / "timing-runner", L / "timing-runner")
    for name in ("baseline.json", "contract.md", "assignments.json"):
        shutil.copy2(S / "breadth-r06" / name, L / name)
    save(L / "preparation.json", {"head": HEAD, "archive_sha256": sha(L / "head.tar"),
        "runner_sha256": sha(L / "timing-runner"), "runner_origin": str(prior),
        "runner_sources": {str(p.relative_to(L)): sha(p) for p in (L / "timing-source").rglob("*") if p.is_file()},
        "approaches": 1})


def build():
    root = L / "installed/project"
    run("build-installed", [PY, "-B", L / "lane.py", "tool", root / "tools/build_ngcc.py",
        "--source", root / "vendor/ngcc", "--output", L / "installed/build",
        "--selection", L / "installed/selection.json", "--work-dir", L / "installed/work",
        "--module-output", L / "installed/modules", "--workers", "1", "--jobs", "1", "--rebuild"], root)
    root = L / "candidate/project"
    run("build-candidate", [PY, "-B", L / "lane.py", "tool", root / "tools/arm_optimization.py", "build",
        "--id", ID, "--parameter", PARAM, "--work", L / "candidate/work",
        "--output", L / "candidate/build", "--jobs", "1"], root)


def install():
    root, build = L / "installed/project", L / "installed/cmake"
    run("reference-configure", [CMAKE, "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF",
        "-DPQFORGE_SELECTION=" + str(L / "installed/selection.json"), "-DPython3_EXECUTABLE=" + PY,
        "-DCMAKE_INSTALL_PREFIX=" + str(L / "installed/prefix")])
    shutil.copytree(L / "installed/modules", build / "modules", dirs_exist_ok=True)
    run("reference-core-build", [CMAKE, "--build", build, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"])
    run("reference-install", [CMAKE, "--install", build])
    assert sha(lib("installed")) == sha(L / f"installed/modules/{ID}/lib/lib{PARAM}.so")
    save(L / "reference-install.json", {"module_sha256": sha(lib("installed")),
        "path": str(lib("installed")), "ordinary_module_installed_byte_identically": True})


def validate():
    api = L / "installed/project/vendor/ngcc/api"
    run("kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
        "-I" + str(api), api / "ngcc_kat.c", api / "drng.c", "-o", L / "ngcc_kat"])
    for side in ("installed", "candidate"):
        run("kat-" + side, [L / "ngcc_kat", "--count", "100", "--timeout", "0",
            "--out-dir", L / ("kat-" + side), lib(side)], allowed=(0, 2))
    run("direct-api", [PY, "-B", L / "api_check.py"], native=True)
    for suffix, extra in (("", []), ("-sanitized", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
        run("oracle-compile" + suffix, ["clang", "-O2", "-std=gnu11", "-fwrapv",
            "-fno-strict-aliasing", *extra, "-I" + str(ref("candidate")), L / "oracle.c",
            base() / "glue/ntt.c", base() / "asm/butterfly.S", "-o", L / ("oracle" + suffix)])
        run("oracle-run" + suffix, [L / ("oracle" + suffix)])
    for p in (L / "kat-installed").glob("*.txt"):
        run("kat-compare-" + p.stem, ["cmp", p, L / "kat-candidate" / p.name])


def formal():
    for batch in range(3):
        for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
            name = f"formal-{side}-{batch}"
            run(name, [L / "timing-runner", "speed-cpu", lib(side), "30", L / (name + ".json"), "56"])
    run("timing-review", [PY, "-B", L / "review.py"], native=True)


def dependencies():
    index = []
    for side in ("installed", "candidate"):
        cwd = L / side / "work/kem-30"
        log = L / side / ("build/kem-30.build.log" if side == "candidate" else "build/kem-30.build.log")
        if not log.exists():
            logs = list((L / "installed").rglob("*.log"))
            logs = [p for p in logs if "clang " in p.read_text(errors="replace") and " -c -o " in p.read_text(errors="replace")]
        else:
            logs = [log]
        for log in logs:
            for line in log.read_text().splitlines():
                if not line.startswith("clang ") or " -c -o " not in line:
                    continue
                cmd = shlex.split(line)
                at = cmd.index("-c")
                cmd = cmd[:at] + ["-M", "-MT", "proof"] + cmd[at+3:]
                name = f"dependency-{side}-{len(index)}"
                run(name, cmd, cwd)
                index.append({"receipt": name, "cwd": str(cwd)})
        for kind, cmd in (("exports", ["nm", "-g", "-U"]), ("imports", ["nm", "-u"]),
                          ("libraries", ["otool", "-L"]), ("load-commands", ["otool", "-l"])):
            run(kind + "-" + side, [*cmd, lib(side)])
    save(L / "dependency-index.json", index)
    run("runner-libraries", ["otool", "-L", L / "timing-runner"])
    run("candidate-disassembly", ["otool", "-tvV", lib("candidate")])
    run("compiler-identity", ["clang", "--version"])
    run("sdk-identity", ["xcrun", "--show-sdk-path"])
    run("host-identity", ["sw_vers"])


if __name__ == "__main__":
    subprocess.check_output = checked
    budget.install()
    action = sys.argv[1]
    if action == "tool":
        filename = sys.argv[2]
        sys.path.insert(0, str(Path(filename).parent))
        sys.argv = sys.argv[2:]
        runpy.run_path(filename, run_name="__main__")
    elif action in ("setup", "build", "install", "validate", "formal", "dependencies"):
        globals()[action]()
    else:
        raise ValueError(action)
