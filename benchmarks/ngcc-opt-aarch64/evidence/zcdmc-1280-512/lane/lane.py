"""Isolated r05 coordinator; ordinary builders and recorded admitted children."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
import sys

LANE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
SUP = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
EXAMPLE = LANE.parent / "thunder512-breadth-r04"
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
PY = "/opt/homebrew/bin/python3.12"
CMAKE = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"
ID = "hash-31"
PARAM = "ZC-DMC-1280-512"
REL = Path("vendor/ngcc/hash-31/ZC-DMC/Implementations")
PLAIN = REL / "lib/low/ZuD-1280/plain/ZuD1280-plain.c"
INSTANCE = REL / "Implementations/Reference_Implementation" / PARAM
BASE = Path("vendor/ngcc-opt-aarch64/hash-31")
sys.path.insert(0, str(SUP / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
counter = 0


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(name, argv, cwd=LANE, allowed=(0,), native=False):
    argv = list(map(str, argv))
    admission = [PY, str(SUP / "run_four_native.py"), *argv] if native else argv
    if (LANE / (name + ".exit.json")).exists():
        assert name == "seal", "Completed tests and formal samples must not be rerun"
        history = LANE / "attempt-history" / name
        history.mkdir(parents=True, exist_ok=True)
        number = len(list(history.iterdir())) + 1
        attempt = history / str(number)
        attempt.mkdir()
        for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"):
            shutil.copy2(LANE / (name + suffix), attempt / (name + suffix))
    write(LANE / (name + ".command.json"), {"argv": argv, "admission_argv": admission, "cwd": str(cwd)})
    with (LANE / (name + ".stdout")).open("wb") as out, (LANE / (name + ".stderr")).open("wb") as err:
        rc = budget.run(admission, cwd=cwd, stdout=out, stderr=err).returncode
    write(LANE / (name + ".exit.json"), {"exit": rc})
    if rc not in allowed:
        raise RuntimeError(f"{name}: exit {rc}")


def checked(argv, **kwargs):
    global counter
    name = f"builder-probe-{os.getpid()}-{counter}"
    counter += 1
    cwd = kwargs.pop("cwd", LANE)
    text = kwargs.pop("text", False)
    run(name, argv, cwd)
    data = (LANE / (name + ".stdout")).read_bytes()
    return data.decode() if text else data


def library(side):
    folder = "installed/prefix/lib/pqforge/modules" if side == "installed" else "candidate/build/modules"
    return LANE / folder / ID / "lib" / ("lib" + PARAM + ".so")


def prepare():
    baseline = json.loads((SUP / "breadth-r05/baseline.json").read_text())
    assert baseline["head"] == HEAD
    run("archive", ["git", "archive", "--format=tar", "-o", LANE / "head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", LANE / "head.tar", "-C", root])
    root = LANE / "candidate/project"
    base = root / BASE
    (base / "asm").mkdir(parents=True)
    # Keep relative header resolution by including frozen headers from glue.
    (base / "glue").mkdir()
    source = (root / PLAIN).read_bytes()
    start = source.index(b"static inline void roundStep(")
    end = source.index(b"\nvoid ZuD1280_plain_Permute_Nrounds", start)
    replacement = b"extern void pqf_zcdmc512_round(ZuD1280_plain64_state *, uint64_t);\nstatic inline void roundStep(ZuD1280_plain64_state *s, uint64_t rc)\n{\n    pqf_zcdmc512_round(s, rc);\n}\n"
    optimized = source[:start] + replacement + source[end:]
    optimized = optimized.replace(b'#include "../ZuD1280.h"', b'#include "../../ngcc/hash-31/ZC-DMC/Implementations/lib/low/ZuD-1280/ZuD1280.h"')
    optimized = optimized.replace(b'#include "ZuD1280-plain.h"', b'#include "../../ngcc/hash-31/ZC-DMC/Implementations/lib/low/ZuD-1280/plain/ZuD1280-plain.h"')
    # Paths are relative to vendor/ngcc-opt-aarch64/hash-31/glue.
    optimized = optimized.replace(b'"../../ngcc/', b'"../../../ngcc/')
    (base / "glue/ZuD1280-plain.c").write_bytes(optimized)
    shutil.copy2(LANE / "round.S", base / "asm/round.S")
    write(base / "implementation.json", {"schema": 1, "id": ID, "parameters": [PARAM],
        "assembly": ["asm/round.S"], "overrides": {PARAM: {"replace": {
            "ZuD1280-plain.c": "glue/ZuD1280-plain.c"}}},
        "description": "Exact ZC-DMC-1280-512 two-column NEON ZuD round; reference API, utilities and twelve constants unchanged.",
        "required_features": []})
    write(LANE / "installed/selection.json", {"schema": 1, "candidates": [
        {"id": ID, "parameters": [PARAM], "backends": ["reference"]}]})
    shutil.copytree(EXAMPLE / "timing-source", LANE / "timing-source")
    shutil.copy2(EXAMPLE / "timing-runner", LANE / "timing-runner")
    write(LANE / "preparation.json", {"head": HEAD, "archive_sha256": sha(LANE / "head.tar"),
        "reference_source_sha256": sha(root / PLAIN), "runner_sha256": sha(LANE / "timing-runner"),
        "runner_origin": str(EXAMPLE), "approach": 1})


def build():
    root = LANE / "installed/project"
    run("build-installed", [PY, "-B", LANE / "lane.py", "builder-child", root / "tools/build_ngcc.py",
        "--source", root / "vendor/ngcc", "--output", LANE / "installed/build",
        "--selection", LANE / "installed/selection.json", "--work-dir", LANE / "installed/work",
        "--module-output", LANE / "installed/modules", "--workers", "1", "--jobs", "1", "--rebuild"], root)
    root = LANE / "candidate/project"
    run("build-candidate", [PY, "-B", LANE / "lane.py", "builder-child", root / "tools/arm_optimization.py", "build",
        "--id", ID, "--parameter", PARAM, "--work", LANE / "candidate/work",
        "--output", LANE / "candidate/build", "--jobs", "1"], root)


def install():
    root = LANE / "installed/project"
    builddir = LANE / "installed/cmake"
    run("reference-configure", [CMAKE, "-S", root, "-B", builddir, "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF",
        "-DPQFORGE_SELECTION=" + str(LANE / "installed/selection.json"),
        "-DPython3_EXECUTABLE=" + PY, "-DCMAKE_INSTALL_PREFIX=" + str(LANE / "installed/prefix")])
    shutil.copytree(LANE / "installed/modules", builddir / "modules", dirs_exist_ok=True)
    run("reference-core-build", [CMAKE, "--build", builddir, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"])
    run("reference-install", [CMAKE, "--install", builddir])
    assert sha(library("installed")) == sha(LANE / "installed/modules" / ID / "lib" / ("lib" + PARAM + ".so"))
    write(LANE / "reference-install.json", {"schema": 1, "module_sha256": sha(library("installed")),
        "path": str(library("installed")), "byte_identical_ordinary_module": True})


def validate():
    api = LANE / "installed/project/vendor/ngcc/api"
    run("kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
        "-I" + str(api), api / "ngcc_kat.c", api / "drng.c", "-o", LANE / "ngcc_kat"])
    for side in ("installed", "candidate"):
        run("kat-" + side, [LANE / "ngcc_kat", "--count", "100", "--out-dir", LANE / ("kat-" + side), library(side)], allowed=(0, 2))
        root = LANE / side / "project"
        source = root / PLAIN if side == "installed" else root / BASE / "glue/ZuD1280-plain.c"
        extra = [] if side == "installed" else [root / BASE / "asm/round.S"]
        run("arithmetic-compile-" + side, ["clang", "-O2", "-fPIC", "-shared",
            "-I" + str(root / REL / "lib/common"), source, *extra,
            "-o", LANE / ("arithmetic-" + side + ".dylib")])
    run("api-oracle", [PY, "-B", LANE / "verify_api.py"], native=True)
    run("parent-api", [PY, "-B", SUP / "breadth-r05/parent_hash_api.py", ID,
        library("installed"), library("candidate"), LANE / "parent-api.json"], native=True)


def formal():
    for batch in range(3):
        for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
            name = f"formal-{side}-{batch}"
            run(name, [LANE / "timing-runner", "speed-cpu", library(side), "30", LANE / (name + ".json"), "56", "256"])
    run("timing-review", [PY, "-B", LANE / "review.py"], native=True)


def dependencies():
    for side in ("installed", "candidate"):
        root = LANE / side
        cwd = root / ("work/" + ID)
        index = []
        for line in (root / ("build/" + ID + ".build.log")).read_text().splitlines():
            if not line.startswith("clang ") or " -c -o " not in line:
                continue
            cmd = shlex.split(line)
            at = cmd.index("-c")
            name = f"dependency-{side}-{len(index)}"
            run(name, cmd[:at] + ["-M", "-MT", "proof"] + cmd[at + 3:], cwd)
            index.append({"receipt": name, "source": cmd[-1], "cwd": str(cwd)})
        write(LANE / ("dependency-index-" + side + ".json"), index)
        for kind, argv in (("exports", ["nm", "-g", "-U"]), ("imports", ["nm", "-u"]), ("libraries", ["otool", "-L"])):
            run(kind + "-" + side, [*argv, library(side)])
    run("runner-libraries", ["otool", "-L", LANE / "timing-runner"])
    run("candidate-disassembly", ["otool", "-tvV", library("candidate")])


def sanitizer():
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        source = root / PLAIN if side == "installed" else root / BASE / "glue/ZuD1280-plain.c"
        extra = [] if side == "installed" else [root / BASE / "asm/round.S"]
        run("sanitizer-compile-" + side, ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
            "-fsanitize=address,undefined", "-fno-sanitize-recover=all",
            "-I" + str(root / INSTANCE), "-I" + str(root / REL / "lib/common"),
            LANE / "sanitizer.c", root / INSTANCE / "CryptHash_AlgorithmInstance.c", source, *extra,
            "-o", LANE / ("sanitizer-" + side)])
        run("sanitizer-run-" + side, [LANE / ("sanitizer-" + side)])


def seal():
    run("seal", [PY, "-B", LANE / "seal.py"], native=True)
    run("patch-check", ["git", "apply", "--check", LANE / "promotion.patch"], LANE / "installed/project")
    run("final-audit", [PY, "-B", LANE / "verify.py"], native=True)


if __name__ == "__main__":
    subprocess.check_output = checked
    budget.install()
    action = sys.argv[1]
    if action == "builder-child":
        filename = sys.argv[2]
        sys.path.insert(0, str(Path(filename).parent))
        sys.argv = sys.argv[2:]
        runpy.run_path(filename, run_name="__main__")
    elif action == "all":
        prepare()
        build()
        install()
        validate()
        sanitizer()
        dependencies()
        formal()
    else:
        globals()[action]()
