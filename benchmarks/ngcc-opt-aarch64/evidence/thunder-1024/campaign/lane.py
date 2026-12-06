"""Isolated Thunder-1024 coordinator; all children use the existing allocation."""
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import runpy

LANE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
SUP = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
HEAD = "95a071083177ccf19fc1c9a5131566254bae957f"
PY = "/opt/homebrew/bin/python3.12"
CMAKE = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"
sys.path.insert(0, str(SUP / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
ORIGINAL_RUN = budget.ORIGINAL_RUN
counter = 0


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(name, argv, cwd=LANE, allowed=(0,), native=False):
    argv = list(map(str, argv))
    admission = [PY, "-B", str(SUP / "run_four_native.py"), *argv] if native else argv
    if (LANE / (name + ".exit.json")).exists():
        history = LANE / "attempt-history" / name
        number = 1
        while (history / str(number)).exists():
            number += 1
        history = history / str(number)
        history.mkdir(parents=True)
        for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"):
            shutil.copy2(LANE / (name + suffix), history / (name + suffix))
    write(LANE / (name + ".command.json"), {"argv": argv, "admission_argv": admission, "cwd": str(cwd)})
    with (LANE / (name + ".stdout")).open("wb") as out, (LANE / (name + ".stderr")).open("wb") as err:
        rc = budget.run(admission, cwd=cwd, stdout=out, stderr=err).returncode
    write(LANE / (name + ".exit.json"), {"exit": rc})
    if rc not in allowed:
        raise RuntimeError(f"{name}: exit {rc}")
    return rc


def checked(argv, **kwargs):
    global counter
    name = "builder-probe-" + str(os.getpid()) + "-" + str(counter)
    counter += 1
    argv = list(map(str, argv))
    cwd = kwargs.pop("cwd", LANE)
    text = kwargs.pop("text", False)
    run(name, argv, cwd)
    value = (LANE / (name + ".stdout")).read_bytes()
    return value.decode() if text else value


def prepare():
    baseline = json.loads((SUP / "breadth-r10/baseline.json").read_text())
    assert baseline["head"] == HEAD
    run("archive", ["git", "archive", "--format=tar", "-o", LANE / "head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        root.mkdir(parents=True, exist_ok=True)
        run("extract-" + side, ["tar", "-xf", LANE / "head.tar", "-C", root])
    root = LANE / "candidate/project"
    base = root / "vendor/ngcc-opt-aarch64/hash-33"
    (base / "asm").mkdir(parents=True, exist_ok=True)
    (base / "glue/thunder1024").mkdir(parents=True, exist_ok=True)
    # Mechanical extraction preserves the submitted non-UTF8 comments and all
    # CryptHash logic. The only source change removes the C pho_step definition.
    ref = root / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation/Thunder-1024"
    arm = root / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-ARM/Implementations/Reference_Implementation/Thunder-1024"
    source = (ref / "CryptHash_AlgorithmInstance.c").read_bytes()
    assert source == (arm / "CryptHash_AlgorithmInstance.c").read_bytes()
    start = source.index(b"void pho_step(u64 state[25]) {")
    end = source.index(b"\n}", start) + 2
    optimized = source[:start] + b"void pho_step(u64 state[25]);" + source[end:]
    # Only legacy comment bytes need escaping for the builder's UTF-8 parser.
    (base / "glue/thunder1024/CryptHash_AlgorithmInstance.c").write_text(
        optimized.decode("utf-8", errors="backslashreplace").encode("ascii", errors="backslashreplace").decode("ascii"))
    shutil.copy2(ref / "CryptHash_AlgorithmInstance.h", base / "glue/thunder1024/CryptHash_AlgorithmInstance.h")
    config_path = base / "implementation.json"
    config = json.loads(config_path.read_text())
    original = json.loads(config_path.read_text())
    config["parameters"].append("Thunder-1024")
    config["overrides"]["Thunder-1024"] = {"replace": {
        "CryptHash_AlgorithmInstance.c": "glue/thunder1024/CryptHash_AlgorithmInstance.c"}}
    write(config_path, config)
    assert config["assembly"] == original["assembly"]
    assert config["overrides"]["Thunder-512"] == original["overrides"]["Thunder-512"]
    preserved = LANE / "installed/project/vendor/ngcc-opt-aarch64/hash-33"
    for path in preserved.rglob("*"):
        if path.is_file() and path.name != "implementation.json":
            assert path.read_bytes() == (base / path.relative_to(preserved)).read_bytes()
    write(LANE / "installed/selection.json", {"schema": 1, "candidates": [
        {"id": "hash-33", "parameters": ["Thunder-1024"], "backends": ["reference"]}]})
    frozen = LANE.parent / "cheetah128-breadth-r03"
    shutil.copytree(frozen / "timing-source", LANE / "timing-source")
    shutil.copy2(frozen / "timing-runner", LANE / "timing-runner")
    write(LANE / "preparation.json", {
        "head": HEAD, "archive_sha256": sha(LANE / "head.tar"),
        "actual_reference": str(ref), "supplied_arm": str(arm),
        "reference_arm_source_equal": True,
        "reference_source_sha256": sha(ref / "CryptHash_AlgorithmInstance.c"),
        "candidate_source_sha256": sha(base / "glue/thunder1024/CryptHash_AlgorithmInstance.c"),
        "runner_sha256": sha(LANE / "timing-runner"),
        "runner_sources": {str(p.relative_to(LANE)): sha(p) for p in (LANE / "timing-source").rglob("*") if p.is_file()}})


def build():
    root = LANE / "installed/project"
    run("build-installed", [PY, "-B", LANE / "lane.py", "builder-child", root / "tools/build_ngcc.py",
        "--source", root / "vendor/ngcc", "--output", LANE / "installed/build",
        "--selection", LANE / "installed/selection.json", "--work-dir", LANE / "installed/work",
        "--module-output", LANE / "installed/modules", "--workers", "1", "--jobs", "1", "--rebuild"], root)
    root = LANE / "candidate/project"
    run("build-candidate", [PY, "-B", LANE / "lane.py", "builder-child", root / "tools/arm_optimization.py", "build",
        "--id", "hash-33", "--parameter", "Thunder-1024", "--work", LANE / "candidate/work",
        "--output", LANE / "candidate/build", "--jobs", "1"], root)


def library(side):
    return LANE / ("installed/prefix/lib/pqforge/modules" if side == "installed" else "candidate/build/modules") / "hash-33/lib/libThunder-1024.so"


def install_reference():
    root = LANE / "installed/project"
    build = LANE / "installed/cmake"
    run("reference-configure-cached", [CMAKE, "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF",
        "-DPQFORGE_SELECTION=" + str(LANE / "installed/selection.json"),
        "-DPython3_EXECUTABLE=" + PY, "-DCMAKE_INSTALL_PREFIX=" + str(LANE / "installed/prefix")])
    shutil.copytree(LANE / "installed/modules", build / "modules", dirs_exist_ok=True)
    run("reference-core-build", [CMAKE, "--build", build, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"])
    run("reference-install", [CMAKE, "--install", build])
    assert sha(library("installed")) == sha(LANE / "installed/modules/hash-33/lib/libThunder-1024.so")
    write(LANE / "reference-install.json", {
        "module_sha256": sha(library("installed")), "path": str(library("installed")),
        "ordinary_builder_receipt": str(LANE / "installed/build/build.json"),
        "installation": "cmake --install of ordinary-builder module and selected reference manifest; byte-identical installed module"})


def validate():
    api = LANE / "installed/project/vendor/ngcc/api"
    run("kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
        "-I" + str(api), api / "ngcc_kat.c", api / "drng.c", "-o", LANE / "ngcc_kat"])
    for side in ("installed", "candidate"):
        run("kat-" + side, [LANE / "ngcc_kat", "--count", "100", "--out-dir", LANE / ("kat-" + side), library(side)], allowed=(0, 2))
    for stem in ("KAT_2_12_Thunder-1024.txt", "KAT_2_23_Thunder-1024.txt"):
        run("kat-compare-" + stem, ["cmp", LANE / "kat-installed" / stem, LANE / "kat-candidate" / stem])
    run("parent-api", [PY, "-B", LANE / "parent_hash_api.py", "hash-33",
        library("installed"), library("candidate"), LANE / "parent-api.json"], native=True)
    run("arithmetic-oracle", [PY, "-B", LANE / "oracle.py"], native=True)


def formal():
    assert not list(LANE.glob("formal-*-?.json")), "one formal sequence only"
    assert (LANE / "parent-api.json").exists()
    assert (LANE / "arithmetic-oracle.json").exists()
    for batch in range(3):
        order = ("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")
        for side in order:
            name = f"formal-{side}-{batch}"
            run(name, [LANE / "timing-runner", "speed-cpu", library(side), "30", LANE / (name + ".json"), "56", "256"])
    run("timing-review", [PY, "-B", LANE / "review.py"], native=True)


def dependencies():
    for side in ("installed", "candidate"):
        root = LANE / side
        cwd = root / "work/hash-33"
        index = []
        for line in (root / "build/hash-33.build.log").read_text().splitlines():
            if not line.startswith("clang ") or " -c -o " not in line:
                continue
            cmd = shlex.split(line)
            at = cmd.index("-c")
            source = cmd[-1]
            cmd = cmd[:at] + ["-M", "-MT", "proof"] + cmd[at + 3:]
            name = f"dependency-{side}-{len(index)}"
            run(name, cmd, cwd)
            index.append({"receipt": name, "source": source, "cwd": str(cwd)})
        write(LANE / ("dependency-index-" + side + ".json"), index)
        for kind, cmd in (("exports", ["nm", "-g", "-U"]), ("imports", ["nm", "-u"]), ("libraries", ["otool", "-L"])):
            run(kind + "-" + side, [*cmd, library(side)])
    run("runner-libraries", ["otool", "-L", LANE / "timing-runner"])
    run("candidate-disassembly", ["otool", "-tvV", library("candidate")])


if __name__ == "__main__":
    # Propagate admission to ordinary builders, including check_output probes.
    subprocess.check_output = checked
    budget.install()
    action = sys.argv[1]
    if action == "prepare":
        prepare()
    elif action == "builder-child":
        filename = sys.argv[2]
        sys.path.insert(0, str(Path(filename).parent))
        sys.argv = sys.argv[2:]
        runpy.run_path(filename, run_name="__main__")
    elif action == "build":
        build()
    elif action == "install":
        install_reference()
    elif action == "validate":
        validate()
    elif action == "formal":
        formal()
    elif action == "dependencies":
        dependencies()
    elif action == "sanitizer":
        for side in ("installed", "candidate"):
            ref = LANE / side / "project/vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation/Thunder-1024"
            source = ref / "CryptHash_AlgorithmInstance.c"
            extra = []
            if side == "candidate":
                base = LANE / "candidate/project/vendor/ngcc-opt-aarch64/hash-33"
                source = base / "glue/thunder1024/CryptHash_AlgorithmInstance.c"
                extra = [base / "asm/pho.S"]
            run("sanitizer-compile-" + side, ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
                "-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-I" + str(ref),
                LANE / "sanitizer.c", source, *extra, "-o", LANE / ("sanitizer-" + side)])
            run("sanitizer-run-" + side, [LANE / ("sanitizer-" + side)])
    elif action == "seal":
        run("seal", [PY, "-B", LANE / "seal.py"], native=True)
    elif action == "patch-check":
        run("patch-check", ["git", "apply", "--check", LANE / "promotion.patch"], LANE / "installed/project")
    elif action == "audit":
        run("final-audit", [PY, "-B", LANE / "verify.py"], native=True)
    elif action == "direct-verify":
        for name in ("parent-api", "arithmetic-oracle"):
            shutil.copy2(LANE / (name + ".json"), LANE / (name + "-initial.json"))
        run("parent-api-via-helper", [PY, "-B", LANE / "parent_hash_api.py", "hash-33",
            library("installed"), library("candidate"), LANE / "parent-api.json"], native=True)
        run("arithmetic-oracle-via-helper", [PY, "-B", LANE / "oracle.py"], native=True)
