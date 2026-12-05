"""Isolated ordinary-build coordinator with retained command receipts."""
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
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
PY = "/opt/homebrew/bin/python3.12"
CMAKE = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"
ID = "hash-32"
PARAM = "ZC-EDMC-1280-512"
LOW = "vendor/ngcc/hash-32/ZC-EDMC/Implementations/lib/low/ZuD-1280"
REF = "vendor/ngcc/hash-32/ZC-EDMC/Implementations/Implementations/Reference_Implementation/" + PARAM
OPT = "vendor/ngcc-opt-aarch64/hash-32"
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
        assert not name.startswith("formal-"), "Formal timing may not be repeated"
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
    name = f"builder-probe-{os.getpid()}-{counter}"
    counter += 1
    text = kwargs.pop("text", False)
    run(name, argv, kwargs.pop("cwd", LANE))
    output = (LANE / (name + ".stdout")).read_bytes()
    return output.decode() if text else output


def optimized_source(root):
    data = (root / LOW / "plain/ZuD1280-plain.c").read_bytes()
    start = data.index(b"void ZuD1280_plain_Permute_Nrounds")
    # Preserve every byte of utility bodies and the original constant array.
    return data[:start] + b"""extern void pqf_zcedmc1280_rounds(ZuD1280_plain64_state *, const uint64_t *, unsigned int);

void ZuD1280_plain_Permute_Nrounds(ZuD1280_plain64_state *state, unsigned int nr)
{
    if (nr > ZUD1280_MAXROUNDS) nr = ZUD1280_MAXROUNDS;
    pqf_zcedmc1280_rounds(state, RC + ZUD1280_MAXROUNDS - nr, nr);
}

void ZuD1280_plain_Permute_6rounds(ZuD1280_plain64_state *state)
{
    pqf_zcedmc1280_rounds(state, RC + 6, 6);
}

void ZuD1280_plain_Permute_12rounds(ZuD1280_plain64_state *state)
{
    pqf_zcedmc1280_rounds(state, RC, 12);
}
"""


def library(side):
    return LANE / ("installed/prefix/lib/pqforge/modules" if side == "installed" else "candidate/build/modules") / ID / "lib" / ("lib" + PARAM + ".so")


def prepare():
    baseline = json.loads((SUP / "breadth-r05/baseline.json").read_text())
    assert baseline["head"] == HEAD
    run("frozen-head", ["git", "rev-parse", HEAD], REPO)
    run("initial-repo-status", ["git", "status", "--porcelain"], REPO)
    assert not (REPO / OPT).exists()
    run("archive", ["git", "archive", "--format=tar", "-o", LANE / "head.tar", HEAD], REPO)
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", LANE / "head.tar", "-C", root])
    root = LANE / "candidate/project"
    base = root / OPT
    (base / "asm").mkdir(parents=True)
    (base / "glue/plain").mkdir(parents=True)
    (base / "glue/plain/ZuD1280-plain.c").write_bytes(optimized_source(root))
    shutil.copy2(root / LOW / "plain/ZuD1280-plain.h", base / "glue/plain")
    shutil.copy2(root / LOW / "ZuD1280.h", base / "glue")
    shutil.copy2(LANE / "rounds.S", base / "asm")
    write(base / "implementation.json", {
        "schema": 1, "id": ID, "parameters": [PARAM], "assembly": ["asm/rounds.S"],
        "overrides": {PARAM: {"replace": {"ZuD1280-plain.c": "glue/plain/ZuD1280-plain.c"}}},
        "description": "ZC-EDMC-1280-512 scalar register-resident ZuD1280 arithmetic leaf; original constants, API and bytewise utility bodies preserved.",
        "required_features": []})
    write(LANE / "installed/selection.json", {"schema": 1, "candidates": [
        {"id": ID, "parameters": [PARAM], "backends": ["reference"]}]})
    prior = LANE.parent / "thunder512-breadth-r04"
    shutil.copytree(prior / "timing-source", LANE / "timing-source")
    shutil.copy2(prior / "timing-runner", LANE / "timing-runner")
    write(LANE / "preparation.json", {"head": HEAD, "archive_sha256": sha(LANE / "head.tar"),
        "runner_sha256": sha(LANE / "timing-runner"), "runner_origin": str(prior),
        "prior_source_manifest_sha256": sha(prior / "source-manifest.json"),
        "runner_sources": {str(p.relative_to(LANE)): sha(p) for p in (LANE / "timing-source").rglob("*") if p.is_file()}})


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
    root, build = LANE / "installed/project", LANE / "installed/cmake"
    run("reference-configure", [CMAKE, "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF",
        "-DPQFORGE_SELECTION=" + str(LANE / "installed/selection.json"),
        "-DPython3_EXECUTABLE=" + PY, "-DCMAKE_INSTALL_PREFIX=" + str(LANE / "installed/prefix")])
    shutil.copytree(LANE / "installed/modules", build / "modules", dirs_exist_ok=True)
    run("reference-core-build", [CMAKE, "--build", build, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"])
    run("reference-install", [CMAKE, "--install", build])
    assert sha(library("installed")) == sha(LANE / "installed/modules" / ID / "lib" / ("lib" + PARAM + ".so"))
    write(LANE / "reference-install.json", {"module_sha256": sha(library("installed")),
        "path": str(library("installed")), "selection": json.loads((LANE / "installed/selection.json").read_text()),
        "installation": "Real cmake --install; byte-identical ordinary O2 reference module"})


def validate():
    api = LANE / "installed/project/vendor/ngcc/api"
    run("kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
        "-I" + str(api), api / "ngcc_kat.c", api / "drng.c", "-o", LANE / "ngcc_kat"])
    for side in ("installed", "candidate"):
        run("kat-" + side, [LANE / "ngcc_kat", "--count", "100", "--out-dir", LANE / ("kat-" + side), library(side)], allowed=(0, 2))
    for left in sorted((LANE / "kat-installed").glob("*.txt")):
        run("kat-compare-" + left.stem, ["cmp", left, LANE / "kat-candidate" / left.name])
    run("parent-api", [PY, "-B", SUP / "breadth-r05/parent_hash_api.py", ID,
        library("installed"), library("candidate"), LANE / "parent-api.json"], native=True)
    run("arithmetic-oracle", [PY, "-B", LANE / "oracle.py"], native=True)


def sanitizer():
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        low = root / LOW
        source = low / "plain/ZuD1280-plain.c"
        extra = []
        if side == "candidate":
            source = root / OPT / "glue/plain/ZuD1280-plain.c"
            extra = [root / OPT / "asm/rounds.S"]
        run("sanitizer-compile-" + side, ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
            "-fsanitize=address,undefined", "-fno-sanitize-recover=all",
            "-I" + str(root / REF), "-I" + str(low.parent.parent / "common"),
            LANE / "sanitizer.c", root / REF / "CryptHash_AlgorithmInstance.c",
            source, *extra, "-o", LANE / ("sanitizer-" + side)])
        run("sanitizer-run-" + side, [LANE / ("sanitizer-" + side)])


def formal():
    for batch in range(3):
        for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
            name = f"formal-{side}-{batch}"
            run(name, [LANE / "timing-runner", "speed-cpu", library(side), "30", LANE / (name + ".json"), "56", "256"])
    run("timing-review", [PY, "-B", LANE / "review.py"], native=True)


def abi():
    run("abi-compile", ["clang", "-O2", LANE / "abi.c", LANE / "abi.S",
        LANE / "candidate/project" / OPT / "asm/rounds.S", "-o", LANE / "abi-probe"])
    run("abi-run", [LANE / "abi-probe"])


def parent_oracle():
    for side in ("installed", "candidate"):
        run("parent-oracle-" + side, [PY, "-B", SUP / "breadth-r05/parent_zc_oracle.py",
            ID, library(side), LANE / ("parent-oracle-" + side + ".json")], native=True)


def harness_dependencies():
    index = []
    for name in ("kat-compile", "sanitizer-compile-installed", "sanitizer-compile-candidate", "abi-compile"):
        receipt = json.loads((LANE / (name + ".command.json")).read_text())
        argv = receipt["argv"]
        at = argv.index("-o")
        argv = argv[:at] + argv[at+2:]
        sources = [s for s in argv if Path(s).suffix in (".c", ".S")]
        flags = [s for s in argv if s not in sources]
        for i, source in enumerate(sources):
            dep = f"dependency-harness-{name}-{i}"
            run(dep, [*flags, "-M", "-MT", "proof", source], Path(receipt["cwd"]))
            index.append({"receipt": dep, "source": source, "cwd": receipt["cwd"]})
    write(LANE / "dependency-index-harness.json", index)


def seal_run():
    run("seal", [PY, "-B", LANE / "seal.py"], native=True)
    run("patch-check", ["git", "apply", "--check", LANE / "promotion.patch"], LANE / "installed/project")
    run("final-audit", [PY, "-B", LANE / "verify.py"], native=True)


def dependencies():
    for side in ("installed", "candidate"):
        root, index = LANE / side, []
        cwd = root / "work" / ID
        for line in (root / "build" / (ID + ".build.log")).read_text().splitlines():
            if not line.startswith("clang ") or " -c -o " not in line:
                continue
            cmd = shlex.split(line)
            at = cmd.index("-c")
            name = f"dependency-{side}-{len(index)}"
            run(name, cmd[:at] + ["-M", "-MT", "proof"] + cmd[at + 3:], cwd)
            index.append({"receipt": name, "source": cmd[-1], "cwd": str(cwd)})
        write(LANE / ("dependency-index-" + side + ".json"), index)
        for kind, cmd in (("exports", ["nm", "-g", "-U"]), ("imports", ["nm", "-u"]), ("libraries", ["otool", "-L"]), ("load-commands", ["otool", "-l"])):
            run(kind + "-" + side, [*cmd, library(side)])
    run("runner-libraries", ["otool", "-L", LANE / "timing-runner"])
    run("candidate-disassembly", ["otool", "-tvV", library("candidate")])
    run("compiler-identity", ["clang", "--version"])
    run("host-identity", ["uname", "-a"])
    run("final-repo-status", ["git", "status", "--porcelain"], REPO)
    assert (LANE / "initial-repo-status.stdout").read_bytes() == (LANE / "final-repo-status.stdout").read_bytes()


if __name__ == "__main__":
    subprocess.check_output = checked
    budget.install()
    action = sys.argv[1]
    if action == "builder-child":
        filename = sys.argv[2]
        sys.path.insert(0, str(Path(filename).parent))
        sys.argv = sys.argv[2:]
        runpy.run_path(filename, run_name="__main__")
    else:
        globals()[action]()
