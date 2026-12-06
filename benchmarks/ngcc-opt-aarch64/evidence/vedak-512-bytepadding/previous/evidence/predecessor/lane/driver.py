"""Single-lane coordinator; all child commands use the existing allocation."""
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tarfile
import time
import runpy

L = Path(__file__).resolve().parent
R = Path("/Users/bytedance/dev/PQForge")
S = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
HEAD = "408916e27cced1a6814ae0e7cb9815bef505b5f0"
PY = "/opt/homebrew/bin/python3.12"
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
    save(L / (name + ".command.json"), {"argv": argv, "cwd": str(cwd),
         "execution_argv": [PY, str(S / "run_four_native.py"), *argv] if computing or not Path(argv[0]).name.startswith("python") else argv,
         "admission": "native" if computing or not Path(argv[0]).name.startswith("python") else "coordinator",
         "threads": 1, "jobs": 1})
    started = time.monotonic()
    with (L / (name + ".stdout")).open("xb") as out, (L / (name + ".stderr")).open("xb") as err:
        execution = [PY, str(S / "run_four_native.py"), *argv] if computing or not Path(argv[0]).name.startswith("python") else argv
        p = budget.run(execution, cwd=cwd, stdout=out, stderr=err)
    save(L / (name + ".exit.json"), {"exit": p.returncode, "elapsed_s": time.monotonic() - started})
    print(name, p.returncode, flush=True)
    if p.returncode not in accepted:
        raise RuntimeError(name)
    return p


def probe(argv, **kwargs):
    global counter
    name = "probe-" + str(counter)
    counter += 1
    run(argv, name, cwd=kwargs.get("cwd", L))
    value = (L / (name + ".stdout")).read_bytes()
    return value.decode() if kwargs.get("text") else value


def lib(side):
    return L / side / "build/modules/hash-27/lib/libVedak-512.so"


def ref(side):
    return L / side / "project/vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-512"


def overlay():
    return L / "candidate/project/vendor/ngcc-opt-aarch64/hash-27"


def coordinator(argv, name, cwd=L):
    return run([PY, "-B", *argv], name, cwd)


action = sys.argv[1]
if action == "setup":
    baseline = json.loads((S / "breadth-r04/baseline.json").read_text())
    assert baseline["head"] == HEAD
    shutil.copy2(S / "breadth-r04/baseline.json", L / "baseline.json")
    shutil.copy2(S / "breadth-r04/contract.md", L / "contract.md")
    run(["git", "-C", R, "archive", "--format=tar", "--output=" + str(L / "frozen.tar"), HEAD], "archive")
    for side in ("installed", "candidate"):
        root = L / side / "project"
        root.mkdir(parents=True)
        with tarfile.open(L / "frozen.tar") as archive:
            members = [m for m in archive.getmembers() if not (m.issym() and m.linkname.startswith("/"))]
            archive.extractall(root, members=members, filter="data")
    assert not overlay().exists()
    (overlay() / "glue/Vedak-512").mkdir(parents=True)
    (overlay() / "asm").mkdir()
    shutil.copy2(L / "sbox.S", overlay() / "asm/sbox.S")
    shutil.copy2(ref("candidate") / "CryptHash_AlgorithmInstance.c", overlay() / "glue/Vedak-512/CryptHash_AlgorithmInstance.c")
    save(overlay() / "implementation.json", {
        "schema": 1, "id": "hash-27", "parameters": ["Vedak-512"], "required_features": [],
        "assembly": ["asm/sbox.S"], "overrides": {"Vedak-512": {"replace": {
            "src/Vedak-512/CryptHash_AlgorithmInstance.c": "glue/Vedak-512/CryptHash_AlgorithmInstance.c"},
            "add": [], "include_dirs": [], "defines": []}}})
    save(L / "reference-selection.json", {"schema": 1, "candidates": [{
        "id": "hash-27", "parameters": ["Vedak-512"], "backends": ["reference"]}]})
    prior = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bwkem128-breadth-r03")
    shutil.copytree(prior / "timing-source", L / "timing-source")
    shutil.copy2(prior / "timing-runner", L / "timing-runner")
    (L / "parent-tools").mkdir()
    for path in (S / "breadth-r03/parent_hash_api.py", S / "breadth-r04/review_hash_samples.py",
                 S / "breadth-r04/review_samples.py", S / "four-worker-budget/budget.py",
                 S / "four-worker-budget/sitecustomize.py", S / "run_four_native.py"):
        shutil.copy2(path, L / "parent-tools" / path.name)
    save(L / "checkpoint.json", {"phase": "prepared", "head": HEAD, "approaches": 1,
         "mechanism": "NEON TBL nibble factorization of apply_S only"})
elif action == "build":
    root = L / "installed/project"
    coordinator([L / "driver.py", "tool", root / "tools/build_ngcc.py", "--source", root / "vendor/ngcc",
        "--output", L / "installed/build", "--selection", L / "reference-selection.json",
        "--work-dir", L / "installed/work", "--module-output", L / "installed/build/modules",
        "--workers", "1", "--jobs", "1", "--rebuild"], "build-installed", root)
    root = L / "candidate/project"
    coordinator([L / "driver.py", "tool", root / "tools/arm_optimization.py", "build", "--id", "hash-27",
        "--parameter", "Vedak-512", "--work", L / "candidate/work",
        "--output", L / "candidate/build", "--jobs", "1"], "build-candidate", root)
elif action == "tool":
    script = Path(sys.argv[2])
    prefix = "tool-" + script.stem + "-"
    def audited_run(argv, *args, **kw):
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
        started = time.monotonic()
        with (L / (name + ".stdout")).open("xb") as out, (L / (name + ".stderr")).open("xb") as err:
            p = budget.run(argv, cwd=cwd, stdout=out, stderr=err, **kw)
        save(L / (name + ".exit.json"), {"exit": p.returncode, "elapsed_s": time.monotonic() - started})
        output = (L / (name + ".stdout")).read_bytes()
        errors = (L / (name + ".stderr")).read_bytes()
        if destination not in (None, subprocess.PIPE):
            destination.write((output + (errors if error_destination == subprocess.STDOUT else b"")).decode())
            destination.flush()
        elif destination is None:
            sys.stdout.buffer.write(output)
        if error_destination is None:
            sys.stderr.buffer.write(errors)
        result = subprocess.CompletedProcess(argv, p.returncode,
            output.decode() if text else output, errors.decode() if text else errors)
        if check:
            result.check_returncode()
        return result
    def audited_output(argv, **kw):
        kw["stdout"] = subprocess.PIPE
        kw["check"] = True
        return audited_run(argv, **kw).stdout
    subprocess.run = audited_run
    subprocess.check_output = audited_output
    sys.path.insert(0, str(script.parent))
    sys.argv = [str(script), *sys.argv[3:]]
    runpy.run_path(str(script), run_name="__main__")
elif action == "preserve-oracle":
    shutil.copy2(L / "oracle.c", L / "oracle-failed-first.c")
elif action in ("compile", "compile-retry"):
    api = L / "installed/project/vendor/ngcc/api"
    if action == "compile":
        run(["clang", "-O2", "-std=gnu11", "-I" + str(api), api / "ngcc_kat.c",
             api / "drng.c", "-o", L / "kat"], "compile-kat")
    for suffix, extra in (("", []), ("-san", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
        run(["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
             "-I" + str(ref("candidate")), *extra, L / "oracle.c", overlay() / "asm/sbox.S",
             "-o", L / ("oracle" + suffix + ("-r1" if action == "compile-retry" else ""))],
             "compile-oracle" + suffix + ("-r1" if action == "compile-retry" else ""))
    if action == "compile":
        run(["clang", "--version"], "compiler-identity")
        run(["sysctl", "-a"], "host-identity")
        run(["otool", "-L", L / "timing-runner"], "runner-dependencies")
elif action == "validate":
    run([L / "oracle-r1"], "oracle-r1")
    run([L / "oracle-san-r1"], "oracle-san-r1")
    run([PY, "-B", S / "breadth-r03/parent_hash_api.py", "hash-27",
         lib("installed"), lib("candidate"), L / "direct-api.json"], "direct-api", computing=True)
    for side in ("installed", "candidate"):
        folder = L / ("kat-" + side)
        folder.mkdir()
        run([L / "kat", "--out-dir", folder, "--count", "100", "--timeout", "0", lib(side)],
            "kat-" + side, accepted=(0, 2))
    files = list((L / "kat-installed").glob("*.txt"))
    assert files
    records = []
    for a in files:
        b = L / "kat-candidate" / a.name
        assert a.read_bytes() == b.read_bytes()
        records.append({"file": a.name, "sha256": sha(a), "records": a.read_text().count("Msg_Len =")})
    save(L / "kat-parity.json", {"exact_equal": True, "files": records})
elif action == "audit":
    subprocess.check_output = probe
    for side in ("installed", "candidate"):
        for name, argv in (("exports", ["nm", "-gU", lib(side)]),
                           ("imports", ["nm", "-u", lib(side)]),
                           ("libraries", ["otool", "-L", lib(side)]),
                           ("load-commands", ["otool", "-l", lib(side)])):
            run(argv, name + "-" + side)
        for i, line in enumerate(line for line in (L / side / "build/hash-27.build.log").read_text().splitlines()
                                 if line.startswith("clang ") and " -c " in line):
            argv = shlex.split(line)
            index = argv.index("-o")
            del argv[index:index + 2]
            argv[argv.index("-c")] = "-M"
            run(argv, f"deps-{side}-{i}", cwd=L / side / "work/hash-27")
    run(["otool", "-tvV", lib("candidate")], "disassembly-candidate")
elif action == "closure":
    original = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/cedrusc-fors-c11-prefix-timing/runs/parent-c11-prefix-timing-01")
    shutil.copytree(original / "harness", L / "runner-provenance")
    shutil.copy2(original / "prepared-source/support.c", L / "timing-source/support.c")
    for side in ("installed", "candidate"):
        shutil.copy2(L / side / "work/hash-27/Makefile", L / side / "selected-Makefile")
    shutil.copy2(L / "candidate/work/hash-27/assembly.mk", L / "candidate/expanded-mapping.mk")
    for name in ("oracle-r1", "oracle-san-r1", "kat"):
        command = json.loads((L / ("compile-" + name + ".command.json")).read_text())["argv"]
        index = command.index("-o")
        del command[index:index + 2]
        command.insert(1, "-M")
        run(command, "deps-" + name)
    run([PY, "--version"], "python-identity", computing=True)
    run(["git", "-C", R, "rev-parse", HEAD + "^{tree}"], "frozen-tree")
    run(["git", "-C", L / "installed/project", "apply", "--check", L / "promotion.patch"], "patch-check")
elif action == "prepare-patch":
    run([PY, "-B", L / "seal.py", "patch"], "prepare-patch", computing=True)
elif action in ("seal", "seal-r1"):
    run([PY, "-B", L / "seal.py", "seal", action], action, computing=True)
elif action == "verify":
    run([PY, "-B", L / "verify.py"], "verify", computing=True)
elif action == "formal":
    for batch in range(3):
        for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
            tag = f"formal-{side}-{batch}"
            run([L / "timing-runner", "speed-cpu", lib(side), "30", L / (tag + ".json"), "56", "256"], tag)
    run([PY, "-B", L / "review.py"], "timing-review", computing=True)
    save(L / "checkpoint.json", {"phase": "formal-complete", "head": HEAD,
         "timing_gate": json.loads((L / "timing-review.json").read_text())["parent_timing_gate"]})
else:
    raise ValueError(action)
