"""Seal exact source, native evidence and a source-only promotion patch."""
import ctypes as C
import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
from lane import L, S, HEAD, ID, PARAM, base, lib, ref, sha


def load(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


files = {}


def snapshot(path):
    path = path.resolve(strict=True)
    key = str(path.relative_to(L)) if path.is_relative_to(L) else str(path)
    target = L / "proof-source" / (key if path.is_relative_to(L) else "external/" + key.lstrip("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    digest = sha(path)
    if not target.exists() or sha(target) != digest:
        if target.exists():
            target.unlink()
        shutil.copy2(path, target)
    assert sha(target) == digest
    files[key] = {"sha256": digest, "snapshot": str(target.relative_to(L))}
    return key


preparation = load(L / "preparation.json")
assert preparation["head"] == HEAD and preparation["archive_sha256"] == sha(L / "head.tar")
original = ref("candidate") / "lib/low/ZuD-1280/plain/ZuD1280-plain.c"
data = original.read_bytes()
start = data.index(b"void ZuD1280_plain_Permute_12rounds(")
assert (base() / "glue/ZuD-1280/plain/ZuD1280-plain.c").read_bytes() == data[:start]
assert (base() / "glue/ZuD-1280/plain/ZuD1280-plain.h").read_bytes() == original.with_suffix(".h").read_bytes()
assert (base() / "glue/ZuD-1280/ZuD1280.h").read_bytes() == (original.parent.parent / "ZuD1280.h").read_bytes()
config = load(base() / "implementation.json")
assert config["id"] == ID and config["parameters"] == [PARAM]
receipt = load(L / "candidate/build/hash-30.build.json")
assert receipt["build_exit"] == 0 and receipt["parameters"] == [PARAM]
for path, digest in receipt["inputs_sha256"].items():
    assert sha(L / "candidate/project" / path) == digest
for side in ("installed", "candidate"):
    for path in (ref(side) / f"Implementations/Reference_Implementation/{PARAM}").glob("*"):
        if path.suffix in (".c", ".h"):
            snapshot(path)
    snapshot(ref(side) / "lib/low/ZuD-1280/plain/ZuD1280-plain.c")
    snapshot(ref(side) / "lib/low/ZuD-1280/plain/ZuD1280-plain.h")
    snapshot(ref(side) / "lib/low/ZuD-1280/ZuD1280.h")
    instance = ref(side) / f"Implementations/Reference_Implementation/{PARAM}"
    for name in ("CryptHash_AlgorithmInstance.c", "CryptHash_AlgorithmInstance.h", "drng.c", "drng.h"):
        assert (instance / name).read_bytes() == (ref("installed") / f"Implementations/Reference_Implementation/{PARAM}" / name).read_bytes()
    root = L / side / "project"
    for path in (root / "tools").rglob("*.py"):
        snapshot(path)
    for name in ("CMakeLists.txt", "vendor/ngcc/hash-30/Makefile", "vendor/ngcc/upstream.json", "metadata/ngcc/candidates.json"):
        snapshot(root / name)
    for path in (root / "cmake").rglob("*"):
        if path.is_file():
            snapshot(path)
    for path in (L / side / "work/api").iterdir():
        if path.suffix in (".c", ".h", ".mk", ".map"):
            snapshot(path)
    for name in ("Makefile", "assembly.mk", ".pqf-source-query.mk"):
        path = L / side / "work/hash-30" / name
        if path.exists():
            snapshot(path)
    snapshot(L / side / "build/hash-30.build.log")
snapshot(L / "installed/selection.json")

patch = ""
for path in sorted(base().rglob("*")):
    if not path.is_file():
        continue
    snapshot(path)
    relative = str(path.relative_to(L / "candidate/project"))
    text = path.read_text()
    assert text.endswith("\n")
    patch += f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n"
    patch += "".join(difflib.unified_diff([], text.splitlines(keepends=True),
        fromfile="/dev/null", tofile="b/" + relative))
(L / "promotion.patch").write_text(patch)

dependencies = {}
for side in ("installed", "candidate", "tests"):
    index = load(L / f"dependency-index-{side}.json")
    for item in index:
        text = (L / (item["receipt"] + ".stdout")).read_text()
        names = shlex.split(text.replace("\\\n", " "))
        assert "proof:" in names
        item["dependencies"] = [snapshot((Path(item["cwd"]) / name).resolve())
                                for name in names if name != "proof:"]
    dependencies[side] = index

prior_path = L.parent / "thunder512-breadth-r04/source-manifest.json"
prior = load(prior_path)["harness"]["harness"]
assert sha(L / "timing-runner") == prior["runner_sha256"] == preparation["runner_sha256"]
for relative, digest in prior["timing_source"].items():
    assert sha(L / relative) == digest
for path in (L / "timing-source").rglob("*"):
    if path.is_file():
        snapshot(path)
snapshot(prior_path)
origin = L.parent / "cedrusc-fors-c11-prefix-timing/runs/parent-c11-prefix-timing-01"
assert sha(origin / "harness/timing-runner") == sha(L / "timing-runner")
provenance = L / "runner-provenance"
provenance.mkdir(exist_ok=True)
for path in (origin / "harness").iterdir():
    if path.suffix in (".json", ".stdout", ".stderr", ".d"):
        shutil.copy2(path, provenance / path.name)
        snapshot(provenance / path.name)
for path in (origin / "harness").glob("*.d"):
    text = path.read_text().replace("\\\n", " ")
    names = shlex.split(text)
    assert names.pop(0).endswith(":")
    for name in names:
        snapshot(Path(name))
snapshot(origin / "prepared-source/support.c")
write(L / "runner-reuse.json", {"schema": 1, "compiled_in_this_lane": False,
    "runner_sha256": sha(L / "timing-runner"), "frozen_sources": prior["timing_source"],
    "original_build_receipts": "runner-provenance", "original_runner_sha256_equal": True,
    "origin": str(origin), "support_source": str(origin / "prepared-source/support.c"),
    "raw_schema": {"schema": 1, "samples": 30, "batches": 3, "hash_repetitions": 256,
        "raw_wall": "hash_batch_elapsed_ns", "raw_cpu": "hash_batch_cpu_elapsed_ns",
        "normalized_wall": "measurements", "normalized_cpu": "cpu_measurements",
        "checksum": "public_case_fnv1a64", "unit": "ns"}})

for path in L.glob("*.py"):
    snapshot(path)
for name in ("sanitizer.c", "abi.c", "abi-probe.S"):
    snapshot(L / name)
for path in (S / "breadth-r05/contract.md", S / "breadth-r05/baseline.json",
             S / "breadth-r05/parent_hash_api.py", S / "breadth-r05/review_hash_samples.py",
             S / "breadth-r05/review_samples.py", S / "four-worker-budget/budget.py",
             S / "four-worker-budget/sitecustomize.py", S / "run_four_native.py"):
    snapshot(path)

libraries = {side: {"path": str(lib(side)), "sha256": sha(lib(side)),
    "backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly"}
    for side in ("installed", "candidate")}
assert libraries["installed"]["sha256"] == load(L / "reference-install.json")["module_sha256"]
full = {}
for side in libraries:
    dll = C.CDLL(str(lib(side)), mode=C.RTLD_LOCAL)
    dll.CryptHash.argtypes = [C.c_int, C.POINTER(C.c_ubyte), C.c_ulonglong, C.POINTER(C.c_ubyte)]
    dll.CryptHash.restype = C.c_int
    message = bytes(range(56))
    source = (C.c_ubyte*56).from_buffer_copy(message)
    output = (C.c_ubyte*64)()
    assert dll.CryptHash(512, source, 448, output) == 0
    assert bytes(source) == message
    digest = bytes(output)
    value = 14695981039346656037
    mutated = bytes([message[0] ^ 128]) + message[1:]
    for buffer in (mutated, digest):
        for byte in len(buffer).to_bytes(8, "little") + buffer:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64)-1)
    checksum = f"{value:016x}"
    for batch in range(3):
        assert load(L / f"formal-{side}-{batch}.json")["public_case_fnv1a64"] == [checksum]*30
    full[side] = {"message_hex": message.hex(), "checksum_message_hex": mutated.hex(),
                  "digest_hex": digest.hex(), "digest_sha256": hashlib.sha256(digest).hexdigest(),
                  "public_case_fnv1a64": checksum}
assert full["installed"] == full["candidate"]
write(L / "formal-full-checksums.json", {"schema": 1, "status": "PASS", "outputs": full})

kat = {}
for path in sorted((L / "kat-installed").glob("*.txt")):
    assert path.read_bytes() == (L / "kat-candidate" / path.name).read_bytes()
    records = path.read_text().count("Msg_Len = ")
    complete = path.name.startswith("KAT_2_12")
    if complete:
        assert records >= 100
    kat[path.name] = {"records": records, "bytes": path.stat().st_size,
        "sha256": sha(path), "exact_equal": True, "complete_message_records": complete}
assert len(kat) == 2
write(L / "kat-parity.json", {"schema": 1, "status": "PASS", "files": kat,
    "official_submitted_vectors_checked": False, "generation_exit_codes": [2, 2],
    "note": "NOKAT/exit 2: no submitted-vector comparison requested. Generated complete files compare exactly."})
api = load(L / "parent-api.json")
oracle = load(L / "arithmetic-oracle.json")
timing = load(L / "timing-review.json")
assert api["status"] == oracle["status"] == "PASS"
decision = "PROMOTE" if timing["parent_timing_gate"] == "PASS" else "HOLD"
for side in libraries:
    assert "PASS 228904" in (L / f"sanitizer-run-{side}.stdout").read_text()
    assert "PASS 1000" in (L / f"abi-{side}.stdout").read_text()
assembly = (base() / "asm/permute.S").read_text()
assert not re.search(r"\b(?:x18|w18|bl|blr)\b", re.sub(r"/\*.*?\*/", "", assembly, flags=re.S))
tools = {}
for name in ("/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/clang",
    "/Library/Developer/CommandLineTools/usr/bin/ld", "/opt/homebrew/bin/python3.12",
    "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake",
    "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib",
    "/Library/Developer/CommandLineTools/usr/lib/clang/21/lib/darwin/libclang_rt.osx.a"):
    path = Path(name).resolve(strict=True)
    tools[name] = {"resolved": str(path), "sha256": sha(path)}
builds = {}
for side in libraries:
    builds[side] = {"compiler_and_linker_argv": [shlex.split(line) for line in
        (L / side / "build/hash-30.build.log").read_text().splitlines() if line.startswith("clang ")],
        "cwd": str(L / side / "work/hash-30"), "build_exit": 0,
        "receipt": f"{side}/build/" + ("build.json" if side == "installed" else "hash-30.build.json")}
manifest = {"schema": 1, "id": ID, "parameter": PARAM, "baseline_head": HEAD,
    "archive_sha256": sha(L / "head.tar"), "files": files, "tools": tools,
    "libraries": libraries, "builds": builds, "dependencies": dependencies,
    "harness": load(L / "runner-reuse.json"),
    "preservation": {"CryptHash_and_DRNG_bytes_equal": True, "headers_bytes_equal": True,
        "C_source_exact_prefix_minus_12round_definition": True,
        "Nrounds_6rounds_and_byte_utilities_unchanged": True},
    "abi": {"calls_per_side": 1000, "preserved": ["x19-x29", "d8-d15 low64", "SP"],
        "leaf": True, "x18_unused": True, "stack_bytes": 80, "stack_alignment": 16},
    "system_library_note": "libSystem.B.dylib is in the macOS shared cache; otool load commands and OS identity retained."}
write(L / "source-manifest.json", manifest)
commands = {}
for path in L.glob("*.command.json"):
    name = path.name.removesuffix(".command.json")
    if name in ("seal", "patch-check", "verify"):
        continue
    exit_record = load(L / (name + ".exit.json"))
    assert exit_record["exit"] in ((0, 2) if name in ("kat-installed", "kat-candidate") else (0,))
    commands[name] = {"command": load(path), "exit": exit_record,
        "stdout": name + ".stdout", "stderr": name + ".stderr"}
write(L / "commands.json", {"schema": 1, "commands": commands, "make_commands": builds,
    "note": "Ordinary builder make stdout/stderr are merged in build logs; other outputs retained separately."})
complete_records = next(v["records"] for v in kat.values() if v["complete_message_records"])
result = {"schema": 1, "decision": decision, "id": ID, "parameter": PARAM, "baseline_head": HEAD,
    "approaches": [{"number": 1, "name": "register-resident scalar twelve-round ZuD leaf",
                    "decision": decision, "formal_runs": 1}],
    "libraries": libraries, "correctness": {"status": "PASS",
        "generated_complete_kat_records": complete_records, "large_message_kat_records": 3,
        "kat_exact_parity": True, "official_vectors_checked": False,
        "parent_api_paired_checks": api["paired_exact_checks"],
        "independent_permutation_cases": oracle["independent_permutation_cases"],
        "nrounds_cases": oracle["nrounds_cases"],
        "independent_complete_hash_cases": oracle["independent_complete_hash_cases"],
        "sanitizer_cases_per_side": 228904, "sanitizer_utility_cases_per_side": 13041,
        "abi_calls_per_side": 1000},
    "performance": timing,
    "artifacts": {"result": "result.json", "report": "RESULT.md", "patch": "promotion.patch",
        "source_manifest": "source-manifest.json", "proof_manifest": "proof-manifest.json",
        "binding": "FINAL-BINDING.json", "commands": "commands.json",
        "kat": "kat-parity.json", "full_checksums": "formal-full-checksums.json"},
    "limitations": ["Generated KAT parity, not official-vector validation.",
        "Assembly is uninstrumented; ASAN/UBSAN cover actual C API, byte utilities and test harness.",
        "No NULL, negative, huge, short-input or unsupported alias probes.",
        "Single-thread complete API timings without hard CPU affinity; one formal series only.",
        "Parent independent oracle calibration, rebuild, review and publication pending."]}
write(L / "result.json", result)
wall = timing["statistics"]["wall"]
cpu = timing["statistics"]["cpu"]
report = f"""# ZC-DM-1280-512 AArch64 Overlay

Decision: {decision}, pending parent source, correctness and ordinary-build review.
Target: hash-30 / ZC-DM-1280-512 only. Frozen HEAD: `{HEAD}`.
One arithmetic approach: register-resident scalar twelve-round `.S` leaf.

## Preservation

Only the portable twelve-round definition is replaced. CryptHash, DRNG, headers,
byte utilities, Nrounds and six-round code remain byte-identical. Actual ordering
is iota/chi/rho/theta/rho with all twelve constants. DM full-state feedforward,
MSB-first suffix/padding, runtime 512/768/1024 acceptance and squeeze are preserved.
The overlay metadata exposes only ZC-DM-1280-512. No specification repairs.
The leaf uses an aligned 80-byte stack frame, preserves x19-x28 and avoids x18.

## Correctness

Exact generated KAT parity: {complete_records} complete records plus three large
message records. NOKAT/exit 2 indicates no official-vector comparison.
Parent guarded API: {api['paired_exact_checks']} exact paired checks, including input
immutability, valid bit/rate/squeeze edges, return codes and post-operation DRNG.
Independent matrix/bit-stream oracle: {oracle['independent_permutation_cases']} permutation,
{oracle['nrounds_cases']} Nrounds and {oracle['independent_complete_hash_cases']} complete hash cases.
ASAN/UBSAN: 228904 complete API and 13041 byte-utility cases per side.
Assembly is not sanitizer-instrumented. Explicit guards cover output and state
boundaries. ABI: 1000 calls per side check x19-x29, d8-d15 low64 and SP.

## Performance

One frozen complete API series: 30 samples x 3 paired batches, alternating
installed/candidate, candidate/installed, installed/candidate. Each sample contains
256 complete calls with 56 message bytes. No formal retiming.
Wall mean: {wall['installed']['hash']['mean_us']:.9f} -> {wall['candidate']['hash']['mean_us']:.9f} us
({wall['e2e_reduction_percent']['mean']:.6f}% reduction).
Wall median: {wall['installed']['hash']['median_us']:.9f} -> {wall['candidate']['hash']['median_us']:.9f} us
({wall['e2e_reduction_percent']['median']:.6f}% reduction).
CPU mean/median reductions: {cpu['e2e_reduction_percent']['mean']:.6f}% /
{cpu['e2e_reduction_percent']['median']:.6f}%.
The hash and end_to_end rows describe the same complete hash API scope.
Raw batch elapsed values, normalized wall/CPU samples and full checksum binding
are retained. Single-thread native measurements without hard CPU affinity.

## Evidence

`result.json` schema 1 binds decision, correctness, libraries and performance.
`source-manifest.json` records selected source/dependency snapshots, ordinary O2
flags, API/module metadata, ABI and frozen harness provenance.
`proof-manifest.json` and `FINAL-BINDING.json` seal evidence bytes.
`commands.json` indexes commands, exits and full outputs; ordinary build receipts
and actual CMake install are retained. `promotion.patch` adds only overlay source.
Full projects, archive and binaries remain in cache. Main repository unchanged
by this lane; parent alone applies, commits and pushes.
"""
(L / "RESULT.md").write_text(report)
excluded = {"proof-manifest.json", "FINAL-BINDING.json", "seal.command.json", "seal.exit.json",
    "seal.stdout", "seal.stderr", "verify.command.json", "verify.exit.json", "verify.stdout",
    "verify.stderr", "seal-verification.json", "patch-check.command.json", "patch-check.exit.json",
    "patch-check.stdout", "patch-check.stderr"}
proof_files = {}
for path in L.rglob("*"):
    if not path.is_file():
        continue
    relative = str(path.relative_to(L))
    if relative in excluded:
        continue
    if (path.parent == L and path.suffix in (".json", ".md", ".py", ".S", ".c", ".patch", ".stdout", ".stderr")
        or relative.startswith(("proof-source/", "timing-source/", "kat-installed/", "kat-candidate/", "runner-provenance/", "attempt-history/"))
        or relative in ("installed/build/build.json", "installed/build/hash-30.build.log",
                        "candidate/build/hash-30.build.json", "candidate/build/hash-30.build.log",
                        "installed/cmake/CMakeCache.txt", "installed/cmake/install_manifest.txt")):
        proof_files[relative] = sha(path)
binary_identities = {**libraries, "runner": {"path": str(L / "timing-runner"), "sha256": sha(L / "timing-runner")},
    "archive": {"path": str(L / "head.tar"), "sha256": sha(L / "head.tar")}}
for name in ("abi", "ngcc_kat", "sanitizer-installed", "sanitizer-candidate"):
    binary_identities[name] = {"path": str(L / name), "sha256": sha(L / name)}
write(L / "proof-manifest.json", {"schema": 1, "hash_algorithm": "sha256", "files": proof_files,
    "excluded_finalization_records": sorted(excluded), "cache_only_binary_identities": binary_identities})
write(L / "FINAL-BINDING.json", {"schema": 1, "decision": decision, "baseline_head": HEAD,
    "files": {name: sha(L / name) for name in ("result.json", "RESULT.md", "promotion.patch",
        "source-manifest.json", "proof-manifest.json")}})
print(json.dumps({"decision": decision, "source_snapshot_files": len(files),
    "proof_files": len(proof_files), "result": str(L / "result.json")}))
