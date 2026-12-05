"""Bind measured Thunder-512 inputs and evidence; no child processes."""
import ctypes as C
import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil

LANE = Path(__file__).resolve().parent
SUP = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
HEAD = "408916e27cced1a6814ae0e7cb9815bef505b5f0"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


files = {}
dependencies = {}


def snapshot(original):
    original = original.resolve(strict=True)
    if original.is_relative_to(LANE):
        key = str(original.relative_to(LANE))
        destination = LANE / "proof-source" / key
    else:
        key = str(original)
        destination = LANE / "proof-source/external" / str(original).lstrip("/")
    destination.parent.mkdir(parents=True, exist_ok=True)
    digest = sha(original)
    if not destination.exists() or sha(destination) != digest:
        if destination.exists():
            destination.unlink()
        shutil.copy2(original, destination)
    assert sha(destination) == digest
    files[key] = {"sha256": digest, "snapshot": str(destination.relative_to(LANE))}
    return key


preparation = load(LANE / "preparation.json")
assert preparation["head"] == HEAD
root = LANE / "candidate/project"
base = root / "vendor/ngcc-opt-aarch64/hash-33"
actual = root / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation/Thunder-512"
arm = root / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-ARM/Implementations/Reference_Implementation/Thunder-512"
source = (actual / "CryptHash_AlgorithmInstance.c").read_bytes()
start = source.index(b"void pho_step(u64 state[25]) {")
end = source.index(b"\n}", start) + 2
expected = source[:start] + b"void pho_step(u64 state[25]);" + source[end:]
candidate = (base / "glue/CryptHash_AlgorithmInstance.c").read_bytes()


def executable_tokens(text):
    return re.sub(rb"/\*.*?\*/|//[^\r\n]*", b"", text, flags=re.S).split()


assert executable_tokens(expected) == executable_tokens(candidate)
assert source == (arm / "CryptHash_AlgorithmInstance.c").read_bytes()
assert (base / "glue/CryptHash_AlgorithmInstance.h").read_bytes() == (actual / "CryptHash_AlgorithmInstance.h").read_bytes()
assert (actual / "CryptHash_AlgorithmInstance.h").read_bytes() == (arm / "CryptHash_AlgorithmInstance.h").read_bytes()
config = load(base / "implementation.json")
assert config["parameters"] == ["Thunder-512"]
receipt = load(LANE / "candidate/build/hash-33.build.json")
assert receipt["build_exit"] == 0 and receipt["parameters"] == ["Thunder-512"]
for relative, digest in receipt["inputs_sha256"].items():
    assert sha(root / relative) == digest
for p in base.rglob("*"):
    if p.is_file():
        snapshot(p)
for directory in (actual, arm):
    for p in directory.iterdir():
        if p.is_file() and p.suffix in (".c", ".h"):
            snapshot(p)

patch = ""
for path in sorted(base.rglob("*")):
    if not path.is_file():
        continue
    relative = str(path.relative_to(root))
    data = path.read_bytes().decode("ascii")
    patch += f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n"
    lines = data.splitlines(keepends=True)
    no_final_newline = not data.endswith("\n")
    if no_final_newline:
        lines[-1] += "\n"
    patch += "".join(difflib.unified_diff([], lines, fromfile="/dev/null", tofile="b/" + relative))
    if no_final_newline:
        patch += "\\ No newline at end of file\n"
(LANE / "promotion.patch").write_bytes(patch.encode("ascii"))

for side in ("installed", "candidate"):
    selected = []
    index = load(LANE / ("dependency-index-" + side + ".json"))
    for item in index:
        text = (LANE / (item["receipt"] + ".stdout")).read_text()
        # clang -M emits Make-escaped paths; shlex handles escaped spaces.
        paths = shlex.split(text.replace("\\\n", " "))
        assert paths.pop(0) == "proof:"
        item["dependencies"] = []
        for filename in paths:
            path = (Path(item["cwd"]) / filename).resolve(strict=True)
            item["dependencies"].append(snapshot(path))
        selected.append(item)
    dependencies[side] = selected
    for p in (LANE / side / "work/api").iterdir():
        if p.is_file() and p.suffix in (".c", ".h", ".mk", ".map"):
            snapshot(p)
    for filename in ("Makefile", "assembly.mk", ".pqf-source-query.mk"):
        p = LANE / side / "work/hash-33" / filename
        if p.is_file():
            snapshot(p)
    for filename in ("tools/arm_optimization.py", "tools/build_ngcc.py",
                     "tools/build_selection.py", "tools/source_snapshot.py",
                     "vendor/ngcc/upstream.json", "metadata/ngcc/candidates.json"):
        snapshot(LANE / side / "project" / filename)
for p in (LANE / "timing-source").rglob("*"):
    if p.is_file():
        snapshot(p)
for p in (SUP / "breadth-r04/baseline.json", SUP / "breadth-r04/contract.md",
          SUP / "breadth-r04/review_hash_samples.py", SUP / "breadth-r04/review_samples.py",
          SUP / "breadth-r03/parent_hash_api.py", SUP / "four-worker-budget/budget.py",
          SUP / "four-worker-budget/sitecustomize.py", SUP / "run_four_native.py"):
    snapshot(p)
for p in LANE.glob("*.py"):
    snapshot(p)
snapshot(LANE / "sanitizer.c")

prior_path = LANE.parent / "cheetah128-breadth-r03/source-manifest.json"
prior = load(prior_path)["harness"]
assert sha(LANE / "timing-runner") == prior["runner_sha256"]
for relative, digest in prior["timing_source"].items():
    assert sha(LANE / relative) == digest
write(LANE / "runner-reuse.json", {
    "reused_from": str(LANE.parent / "cheetah128-breadth-r03/timing-runner"),
    "prior_source_manifest": str(prior_path), "prior_source_manifest_sha256": sha(prior_path),
    "harness": prior, "all_frozen_source_hashes_equal": True,
    "compiled_in_this_lane": False,
    "native_hash_batch_schema": {
        "schema": 1, "unit": "ns", "hash_repetitions": 256, "samples": 30,
        "raw_wall_key": "hash_batch_elapsed_ns", "raw_cpu_key": "hash_batch_cpu_elapsed_ns",
        "normalized_wall_key": "measurements", "normalized_cpu_key": "cpu_measurements",
        "checksum_key": "public_case_fnv1a64"}})

libraries = {}
for side, path in (
    ("installed", LANE / "installed/prefix/lib/pqforge/modules/hash-33/lib/libThunder-512.so"),
    ("candidate", LANE / "candidate/build/modules/hash-33/lib/libThunder-512.so")):
    libraries[side] = {"path": str(path), "sha256": sha(path),
        "backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly"}
assert libraries["installed"]["sha256"] == load(LANE / "reference-install.json")["module_sha256"]

# Bind the entire measured digest to the frozen runner's public-buffer checksum.
full_outputs = {}
for side, identity in libraries.items():
    lib = C.CDLL(identity["path"], mode=C.RTLD_LOCAL)
    ptr = C.POINTER(C.c_ubyte)
    lib.CryptHash.argtypes = [C.c_int, ptr, C.c_ulonglong, ptr]
    lib.CryptHash.restype = C.c_int
    message = bytes(range(56))
    source = (C.c_ubyte * 56).from_buffer_copy(message)
    output = (C.c_ubyte * 64)()
    assert lib.CryptHash(512, source, 448, output) == 0
    digest = bytes(output)
    mutated = bytes([message[0] ^ 128]) + message[1:]
    value = 14695981039346656037
    for buffer in (mutated, digest):
        for byte in len(buffer).to_bytes(8, "little") + buffer:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64)-1)
    checksum = f"{value:016x}"
    for batch in range(3):
        raw = load(LANE / f"formal-{side}-{batch}.json")
        assert raw["public_case_fnv1a64"] == [checksum] * 30
    full_outputs[side] = {"message_hex": message.hex(), "digest_hex": digest.hex(),
                          "digest_sha256": hashlib.sha256(digest).hexdigest(),
                          "public_case_fnv1a64": checksum}
assert full_outputs["installed"] == full_outputs["candidate"]
write(LANE / "formal-full-checksums.json", {"schema": 1, "status": "PASS", "outputs": full_outputs})

tools = {}
for filename in ("/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/clang",
                 "/opt/homebrew/bin/python3.12",
                 "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake",
                 "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"):
    p = Path(filename).resolve(strict=True)
    tools[filename] = {"resolved": str(p), "sha256": sha(p)}

builds = {}
for side in ("installed", "candidate"):
    log = LANE / side / "build/hash-33.build.log"
    compiles = [shlex.split(line) for line in log.read_text().splitlines() if line.startswith("clang ")]
    builds[side] = {"compiler_and_linker_argv": compiles, "log": str(log.relative_to(LANE)),
                   "build_exit": 0, "cwd": str(LANE / side / "work/hash-33"),
                   "receipt": str((LANE / side / "build" / ("build.json" if side == "installed" else "hash-33.build.json")).relative_to(LANE))}
manifest = {"schema": 1, "id": "hash-33", "parameter": "Thunder-512",
    "baseline_head": HEAD, "archive_sha256": sha(LANE / "head.tar"),
    "executable_c_tokens_equal_except_removed_pho_definition": True,
    "header_bytes_equal": True, "actual_reference_platform": "Thunder-X86",
    "builds": builds, "libraries": libraries, "harness": load(LANE / "runner-reuse.json"),
    "tools": tools, "dependencies": dependencies, "files": files,
    "system_library_note": "/usr/lib/libSystem.B.dylib is loaded from the macOS shared cache; otool identities are retained."}
write(LANE / "source-manifest.json", manifest)

kat = {}
for stem in ("KAT_2_12_Thunder-512.txt", "KAT_2_23_Thunder-512.txt"):
    left, right = LANE / "kat-installed" / stem, LANE / "kat-candidate" / stem
    assert left.read_bytes() == right.read_bytes()
    count = sum(line.startswith("Msg_Len = ") for line in left.read_text().splitlines())
    kat[stem] = {"records": count, "sha256": sha(left), "exact_equal": True,
                 "complete_message_records": stem.startswith("KAT_2_12")}
assert kat["KAT_2_12_Thunder-512.txt"]["records"] >= 100
write(LANE / "kat-parity.json", {"schema": 1, "status": "PASS", "files": kat,
    "generation_exits": [load(LANE / ("kat-" + side + ".exit.json")) for side in libraries],
    "official_submitted_vectors_checked": False,
    "generation_status_note": "NOKAT/exit2 means generated files were not compared to a submitted-vector source; exact generated parity passed."})
api = load(LANE / "parent-api.json")
oracle = load(LANE / "arithmetic-oracle.json")
timing = load(LANE / "timing-review.json")
assert api["status"] == oracle["status"] == "PASS"
assert timing["parent_timing_gate"] == "PASS"
for side in libraries:
    assert load(LANE / ("sanitizer-run-" + side + ".exit.json"))["exit"] == 0
    assert "PASS 65552" in (LANE / ("sanitizer-run-" + side + ".stdout")).read_text()

commands = {}
for p in LANE.glob("*.command.json"):
    name = p.name.removesuffix(".command.json")
    if name in ("seal", "final-audit", "patch-check"):
        continue
    commands[name] = {"command": load(p), "exit": load(LANE / (name + ".exit.json")),
                     "stdout": name + ".stdout", "stderr": name + ".stderr"}
write(LANE / "commands.json", {"schema": 1, "commands": commands,
    "initial_prepare_failure": load(LANE / "prepare-initial-failure.json"),
    "make_compiler_commands": builds,
    "note": "Build make stdout/stderr are merged in normal builder logs; per-native probe/test stdout and stderr are separate."})

result = {"schema": 1, "decision": "PROMOTE", "id": "hash-33", "parameter": "Thunder-512",
    "baseline_head": HEAD, "approaches": [{"number": 1, "name": "fixed-immediate scalar AArch64 PHO",
        "decision": "PROMOTE", "formal_runs": 1}], "libraries": libraries,
    "correctness": {"generated_complete_kat_records": 4097, "large_message_kat_records": 3,
        "kat_exact_parity": True, "official_vectors_checked": False,
        "parent_api_paired_checks": api["paired_exact_checks"],
        "independent_pho_permutation_cases": oracle["independent_pho_and_permutation_cases"],
        "independent_complete_hash_cases": oracle["independent_complete_hash_cases"],
        "sanitizer_cases_per_side": 65552, "status": "PASS"},
    "performance": timing, "artifacts": {"result": "result.json", "report": "RESULT.md",
        "patch": "promotion.patch", "source_manifest": "source-manifest.json",
        "proof_manifest": "proof-manifest.json", "binding": "FINAL-BINDING.json",
        "commands": "commands.json", "kat": "kat-parity.json",
        "full_checksums": "formal-full-checksums.json"},
    "limitations": ["No official-vector comparison, optional 2^33-bit KAT or million-iteration KAT.",
        "Assembly is not sanitizer-instrumented; actual C/harness scope and explicit guards are documented.",
        "Single-thread native timing without hard CPU affinity; complete hash calls only.",
        "No NULL, negative length, physically short input, huge bit length or unsupported aliasing probes.",
        "Parent publication and independent rebuild are pending; main repository unchanged by this lane."]}
write(LANE / "result.json", result)

proof_files = {}
excluded = {"proof-manifest.json", "FINAL-BINDING.json", "seal.command.json",
            "seal.exit.json", "seal.stdout", "seal.stderr", "final-audit.command.json",
            "final-audit.exit.json", "final-audit.stdout", "final-audit.stderr",
            "seal-verification.json", "patch-check.command.json", "patch-check.exit.json",
            "patch-check.stdout", "patch-check.stderr"}
for p in LANE.rglob("*"):
    if not p.is_file():
        continue
    relative = str(p.relative_to(LANE))
    if relative in excluded:
        continue
    if p.parent == LANE and (p.suffix in (".json", ".md", ".py", ".S", ".c", ".patch", ".stdout", ".stderr")):
        proof_files[relative] = sha(p)
    elif relative.startswith(("proof-source/", "timing-source/", "kat-installed/", "kat-candidate/", "attempt-history/")):
        proof_files[relative] = sha(p)
    elif relative in ("installed/build/build.json", "installed/build/hash-33.build.log",
                      "candidate/build/hash-33.build.json", "candidate/build/hash-33.build.log"):
        proof_files[relative] = sha(p)
write(LANE / "proof-manifest.json", {"schema": 1, "hash_algorithm": "sha256",
    "files": proof_files, "excluded_finalization_records": sorted(excluded),
    "cache_only_binary_identities": {**libraries, "runner": {"path": str(LANE / "timing-runner"), "sha256": sha(LANE / "timing-runner")}},
    "full_archive_and_projects": "Retained in cache, archive and selected inputs bound by source-manifest.json; not copied into publication evidence."})
binding = {name: sha(LANE / name) for name in ("result.json", "RESULT.md", "promotion.patch",
           "source-manifest.json", "proof-manifest.json")}
write(LANE / "FINAL-BINDING.json", {"schema": 1, "decision": "PROMOTE", "baseline_head": HEAD,
    "files": binding})
print(json.dumps({"decision": "PROMOTE", "result": str(LANE / "result.json"),
                  "source_snapshot_files": len(files), "proof_files": len(proof_files)}))
