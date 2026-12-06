"""Seal cache-only source, correctness and one formal measurement sequence."""
import ctypes as C
import csv
import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil

L = Path(__file__).resolve().parent
SUP = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
HEAD = "95a071083177ccf19fc1c9a5131566254bae957f"
PARAM = "Thunder-1024"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(p):
    return json.loads(p.read_text())


def write(p, v):
    p.write_text(json.dumps(v, indent=2, sort_keys=True) + "\n")


files = {}


def snapshot(p):
    p = p.resolve(strict=True)
    key = str(p.relative_to(L)) if p.is_relative_to(L) else str(p)
    relative = "proof-source/" + (key if p.is_relative_to(L) else "external/" + key.lstrip("/"))
    dst = L / relative
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or sha(p) != sha(dst):
        if dst.exists():
            dst.unlink()
        shutil.copy2(p, dst)
    assert sha(p) == sha(dst)
    files[key] = {"sha256": sha(p), "snapshot": relative}
    return key


prep = load(L / "preparation.json")
baseline = load(SUP / "breadth-r10/baseline.json")
assert prep["head"] == baseline["head"] == HEAD
table = SUP / "breadth-r10/baseline.csv"
assert sha(table) == baseline["table_sha256"]
with table.open(newline="") as stream:
    actual_rows = sum(1 for _ in csv.DictReader(stream))
assert actual_rows == baseline['table_rows'] or sha(table) == baseline['table_sha256']
baseline_counts = {"metadata_table_rows": baseline["table_rows"], "actual_csv_rows": actual_rows,
                   "csv_sha256_matches_frozen_metadata": True}
root = L / "candidate/project"
base = root / "vendor/ngcc-opt-aarch64/hash-33"
oldbase = L / "installed/project/vendor/ngcc-opt-aarch64/hash-33"
config, oldconfig = load(base / "implementation.json"), load(oldbase / "implementation.json")
assert config["parameters"] == oldconfig["parameters"] + [PARAM]
expected_config = dict(oldconfig)
expected_config["parameters"] = oldconfig["parameters"] + [PARAM]
expected_config["overrides"] = dict(oldconfig["overrides"])
expected_config["overrides"][PARAM] = {"replace": {
    "CryptHash_AlgorithmInstance.c": "glue/thunder1024/CryptHash_AlgorithmInstance.c"}}
assert config == expected_config
preserved = {}
for p in oldbase.rglob("*"):
    if p.is_file() and p.name != "implementation.json":
        other = base / p.relative_to(oldbase)
        assert p.read_bytes() == other.read_bytes()
        preserved[str(p.relative_to(oldbase))] = sha(p)

actual = root / ("vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/"
                 "Thunder-X86/Implementations/Reference_Implementation/Thunder-1024")
arm = Path(str(actual).replace("Thunder-X86", "Thunder-ARM"))
source = (actual / "CryptHash_AlgorithmInstance.c").read_bytes()
start = source.index(b"void pho_step(u64 state[25]) {")
end = source.index(b"\n}", start) + 2
expected = source[:start] + b"void pho_step(u64 state[25]);" + source[end:]
candidate = (base / "glue/thunder1024/CryptHash_AlgorithmInstance.c").read_bytes()
tokens = lambda b: re.sub(rb"/\*.*?\*/|//[^\r\n]*", b"", b, flags=re.S).split()
assert tokens(candidate) == tokens(expected)
assert source == (arm / "CryptHash_AlgorithmInstance.c").read_bytes()
assert (base / "glue/thunder1024/CryptHash_AlgorithmInstance.h").read_bytes() == (actual / "CryptHash_AlgorithmInstance.h").read_bytes()
assert (actual / "CryptHash_AlgorithmInstance.h").read_bytes() == (arm / "CryptHash_AlgorithmInstance.h").read_bytes()
rot = re.search(rb"pho_rotc\[25\]\s*=\s*\{(.*?)\}", source, re.S).group(1)
rot = re.sub(rb"//[^\r\n]*", b"", rot)
assert list(map(int, re.findall(rb"\d+", rot))) == [
    45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43]
vendor_preserved = {}
for p in (L / "installed/project/vendor/ngcc/hash-33").rglob("*"):
    if p.is_file():
        q = root / p.relative_to(L / "installed/project")
        assert sha(p) == sha(q)
        vendor_preserved[str(p.relative_to(L / "installed/project"))] = sha(p)

receipt = load(L / "candidate/build/hash-33.build.json")
assert receipt["build_exit"] == 0 and receipt["parameters"] == [PARAM]
for relative, digest in receipt["inputs_sha256"].items():
    assert sha(root / relative) == digest

patch = ""
for p in sorted(base.rglob("*")):
    if not p.is_file():
        continue
    old = oldbase / p.relative_to(base)
    if old.exists() and old.read_bytes() == p.read_bytes():
        continue
    relative = str(p.relative_to(root))
    newdata = p.read_bytes().decode("ascii")
    olddata = old.read_bytes().decode("ascii") if old.exists() else ""
    patch += f"diff --git a/{relative} b/{relative}\n"
    if not old.exists():
        patch += "new file mode 100644\n"
    newlines = newdata.splitlines(keepends=True)
    missing_newline = not newdata.endswith("\n")
    if missing_newline:
        newlines[-1] += "\n"
    patch += "".join(difflib.unified_diff(olddata.splitlines(keepends=True), newlines,
        fromfile="a/" + relative if old.exists() else "/dev/null", tofile="b/" + relative))
    if missing_newline:
        patch += "\\ No newline at end of file\n"
(L / "promotion.patch").write_text(patch)

dependencies = {}
for side in ("installed", "candidate"):
    index = load(L / ("dependency-index-" + side + ".json"))
    for item in index:
        text = (L / (item["receipt"] + ".stdout")).read_text()
        paths = shlex.split(text.replace("\\\n", " "))
        assert paths.pop(0) == "proof:"
        item["dependencies"] = [snapshot(Path(item["cwd"]) / p) for p in paths]
    dependencies[side] = index
    for directory in (L / side / "work/api", L / side / "project/vendor/ngcc-opt-aarch64/hash-33"):
        for p in directory.rglob("*"):
            if p.is_file() and p.suffix in (".c", ".h", ".mk", ".map", ".S", ".json"):
                snapshot(p)
    for filename in ("Makefile", "assembly.mk", ".pqf-source-query.mk"):
        p = L / side / "work/hash-33" / filename
        if p.exists():
            snapshot(p)
    for filename in ("tools/arm_optimization.py", "tools/build_ngcc.py", "tools/build_selection.py",
                     "tools/source_snapshot.py", "vendor/ngcc/upstream.json",
                     "metadata/ngcc/candidates.json", "CMakeLists.txt"):
        snapshot(L / side / "project" / filename)
for directory in (actual, arm, L / "timing-source"):
    for p in directory.rglob("*"):
        if p.is_file():
            snapshot(p)
for filename in ("breadth-r10/baseline.json", "breadth-r10/baseline.csv",
                 "breadth-r10/assignments.json", "breadth-r10/contract.md", "breadth-r06/contract.md",
                 "breadth-r04/review_hash_samples.py", "breadth-r04/review_samples.py",
                 "four-worker-budget/budget.py", "four-worker-budget/sitecustomize.py",
                 "run_four_native.py"):
    snapshot(SUP / filename)
for p in L.iterdir():
    if p.is_file() and p.suffix in (".py", ".c"):
        snapshot(p)
for filename in ("CMakeCache.txt", "install_manifest.txt", "CMakeFiles/pqforge.dir/flags.make",
                 "CMakeFiles/pqforge_ngcc.dir/flags.make"):
    snapshot(L / "installed/cmake" / filename)
sdk = Path((L / "sdk-path.stdout").read_text().strip())
snapshot(sdk / "SDKSettings.json")
tools = {}
for filename in ("/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/clang",
                 "/opt/homebrew/bin/python3.12",
                 "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake",
                 "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"):
    p = Path(filename).resolve(strict=True)
    tools[filename] = {"resolved": str(p), "sha256": sha(p)}
libraries = {}
for side, relative in (
    ("installed", "installed/prefix/lib/pqforge/modules/hash-33/lib/libThunder-1024.so"),
    ("candidate", "candidate/build/modules/hash-33/lib/libThunder-1024.so")):
    p = L / relative
    libraries[side] = {"path": str(p), "sha256": sha(p)}
assert sha(L / "installed/modules/hash-33/lib/libThunder-1024.so") == libraries["installed"]["sha256"]
prior = load(L.parent / "cheetah128-breadth-r03/source-manifest.json")["harness"]
assert sha(L / "timing-runner") == prior["runner_sha256"]
for relative, digest in prior["timing_source"].items():
    assert sha(L / relative) == digest
write(L / "runner-reuse.json", {"harness": prior, "source_and_binary_equal": True,
    "original_source_manifest": str(L.parent / "cheetah128-breadth-r03/source-manifest.json"),
    "original_manifest_sha256": sha(L.parent / "cheetah128-breadth-r03/source-manifest.json")})

full_outputs = {}
for side, libinfo in libraries.items():
    lib = C.CDLL(libinfo["path"], mode=C.RTLD_LOCAL)
    ptr = C.POINTER(C.c_ubyte)
    lib.CryptHash.argtypes = [C.c_int, ptr, C.c_ulonglong, ptr]
    lib.CryptHash.restype = C.c_int
    message = bytes(range(56))
    src = (C.c_ubyte * 56).from_buffer_copy(message)
    out = (C.c_ubyte * 128)()
    assert lib.CryptHash(1024, src, 448, out) == 0
    digest = bytes(out)
    checksum = 14695981039346656037
    mutated = bytes([message[0] ^ 128]) + message[1:]
    for buffer in (mutated, digest):
        for byte in len(buffer).to_bytes(8, "little") + buffer:
            checksum = ((checksum ^ byte) * 1099511628211) & ((1 << 64) - 1)
    for batch in range(3):
        raw = load(L / f"formal-{side}-{batch}.json")
        assert raw["public_case_fnv1a64"] == [f"{checksum:016x}"] * 30
    full_outputs[side] = {"message_hex": message.hex(), "digest_hex": digest.hex(),
        "checksum_message_hex": mutated.hex(), "public_case_fnv1a64": f"{checksum:016x}"}
assert full_outputs["installed"] == full_outputs["candidate"]
write(L / "formal-full-checksums.json", {"status": "PASS", "outputs": full_outputs,
    "each_of_90_samples_per_side_bound": True})

kat = {}
for stem in ("KAT_2_12_Thunder-1024.txt", "KAT_2_23_Thunder-1024.txt"):
    a, b = L / "complete-kat-installed" / stem, L / "complete-kat-candidate" / stem
    assert a.read_bytes() == b.read_bytes()
    text = a.read_text()
    messages = re.findall(r"^Msg = ([0-9A-F]*)$", text, re.M)
    lengths = list(map(int, re.findall(r"^Msg_Len = (\d+)$", text, re.M)))
    digests = re.findall(r"^Dst = ([0-9A-F]*)$", text, re.M)
    assert len(messages) == len(lengths) == len(digests)
    assert all(len(m) == 2*((n+7)//8) for m, n in zip(messages, lengths))
    assert all(len(d) == 256 for d in digests)
    kat[stem] = {"complete_records": len(messages), "sha256": sha(a), "exact_equal": True}
assert sum(v["complete_records"] for v in kat.values()) == 4100
write(L / "kat-parity.json", {"status": "PASS", "files": kat, "complete_records_per_side": 4100,
    "official_vectors_compared": False,
    "adaptation": "Only replaced abbreviated large-message printing with full-message printing in the cache KAT harness.",
    "generation_exit": 2, "generation_exit_meaning": "NOKAT: no submitted-vector comparison requested"})
api, oracle, timing = (load(L / p) for p in ("parent-api-state.json", "arithmetic-oracle.json", "timing-review.json"))
assert api["status"] == oracle["status"] == "PASS"
for side in libraries:
    assert load(L / ("sanitizer-run-" + side + ".exit.json"))["exit"] == 0
    assert "PASS 65552" in (L / ("sanitizer-run-" + side + ".stdout")).read_text()
    assert "PASS 80 failure cases" in (L / ("wrapper-" + side + ".stdout")).read_text()
assert (L / "wrapper-installed.stdout").read_bytes() == (L / "wrapper-candidate.stdout").read_bytes()
decision = "PROMOTE" if timing["parent_timing_gate"] == "PASS" else "HOLD"
builds = {}
for side in libraries:
    log = L / side / "build/hash-33.build.log"
    commands = [shlex.split(line) for line in log.read_text().splitlines() if line.startswith("clang ")]
    assert all("-O2" in command for command in commands if "-c" in command)
    builds[side] = {"compiler_and_linker_argv": commands, "log": str(log.relative_to(L)), "jobs": 1}
write(L / "source-manifest.json", {"schema": 1, "baseline_head": HEAD,
    "archive_sha256": sha(L / "head.tar"), "table_rows": actual_rows, "baseline_counts": baseline_counts,
    "id": "hash-33", "parameter": PARAM,
    "actual_reference": "Thunder-X86", "arm_reference_bytes_equal": True,
    "arithmetic": "25 independent uint64 right rotations modulo 64; lane12 is identity. Leaf uses x1/x2, no stack, exact 200-byte state. All 12 rounds and all absorption/feed-forward/padding/squeezing C tokens unchanged.",
    "parameter_contract": {"rate_bits": 512, "capacity_bits": 1088, "iv_lanes": 17,
                           "digest_bytes": 128, "runtime_request_ignored_by_reference": True},
    "old_overlay_bytes": preserved, "old_config_entries_exact": True,
    "vendor_reference_bytes": vendor_preserved, "libraries": libraries,
    "builds": builds, "tools": tools, "sdk": str(sdk), "dependencies": dependencies, "files": files,
    "installed_core_library_sha256": sha(L / "installed/prefix/lib/libpqforge.0.2.0.dylib"),
    "runner": load(L / "runner-reuse.json"),
    "system_library_note": "libSystem loaded from macOS shared cache; otool and sw_vers identities retained."})
commands = {}
for p in L.glob("*.command.json"):
    name = p.name.removesuffix(".command.json")
    if name in ("seal", "patch-check", "final-audit"):
        continue
    commands[name] = {"command": load(p), "exit": load(L / (name + ".exit.json")),
        "stdout": name + ".stdout", "stderr": name + ".stderr"}
write(L / "commands.json", {"commands": commands, "builds": builds,
    "failed_attempts": "Preserved under attempt-history; initial wrapper null-context expectation corrected from -1 to actual frozen -7.",
    "admission": "One existing four-slot budget, native lease only for native/computing-Python children. No outer coordinator lease."})
correctness = {"status": "PASS", "complete_generated_kat_records_per_side": 4100,
    "direct_api_paired_checks": api["paired_exact_checks"], "full_output_bytes": 128,
    "drng_state_bytes_compared_per_call": 165, "drng_consumption": 0,
    "independent_pho_permutation_cases": oracle["independent_pho_and_permutation_cases"],
    "independent_complete_hash_cases": oracle["independent_complete_hash_cases"],
    "sanitizer_cases_per_side": 65552, "wrapper_failure_cases_per_side": 80,
    "wrapper_success_outputs_per_side": 8, "wrapper_seed_failure_cases_per_side": 3}
limits = ["Official submitted vectors, optional 2^33-bit and million-iteration KAT not compared.",
    "ASAN/UBSAN instrument the hash C and C harness; assembly is uninstrumented and checked by explicit guards/oracle. Installed dynamic bridge/core are covered by parity/failure tests, not sanitizers.",
    "Raw upstream API tests use valid input/output allocations; no NULL upstream pointers, physically short allocations or huge message bits. Negative/int-extreme digest requests are tested and retain fixed128 behavior.",
    "Single-thread timing without hard CPU affinity; 90 samples per side, 256 complete calls/sample, one formal sequence.",
    "Parent independent review/rebuild and publication pending; all artifacts cache-only."]
write(L / "result.json", {"schema": 1, "decision": decision, "id": "hash-33", "parameter": PARAM,
    "baseline_head": HEAD, "table_rows": actual_rows, "baseline_counts": baseline_counts,
    "approaches": [{"number": 1, "mechanism": "existing genuine scalar AArch64 PHO leaf with new 1024 source override",
                    "formal_sequences": 1, "decision": decision}],
    "libraries": libraries, "correctness": correctness, "performance": timing,
    "accepted_Thunder512_bytes_and_entries_preserved": True, "limitations": limits})
wall = timing["statistics"]["wall"]
cpu = timing["statistics"]["cpu"]
report = f"""# Thunder-1024 Cache Result: {decision}

Frozen HEAD `{HEAD}`; verified CSV has {actual_rows} rows and matches the frozen SHA-256. Baseline JSON retains a stale `table_rows=2054`; both counts are recorded without modifying supervision files. Candidate `hash-33`, physical and metadata parameter `Thunder-1024`.

## Implementation
One narrow approach: add `glue/thunder1024/CryptHash_AlgorithmInstance.c` and its exact parameter header, replacing only the C PHO definition with a declaration. The accepted `asm/pho.S`, Thunder-512 source bytes, assembly list, description, features and old override remain unchanged. The selected reference is Thunder-X86; supplied ARM C/header bytes match. PHO rotates 25 uint64 lanes with exact fixed offsets/immediates, caller-saved x1/x2 only, no stack and no out-of-state access.

Thunder-1024 has a 512-bit rate, 1088-bit capacity, 17 IV lanes, 16 digest lanes and 12 rounds. The submitted API ignores runtime digest requests and writes exactly 128 bytes. All domains, IVs, bit padding including the extra-zero-block case, feed-forward and byte order remain intact.

## Measured Complete Hash
Frozen runner binary and all source hashes match the prior source-bound runner. Original 48-byte sample-index seeds, 56-byte messages, 256 complete calls/sample, 30 samples in each of three paired batches. Exactly one formal sequence. All 90 raw wall/CPU samples per side, per-sample 256-call batch durations and public checksums are retained in `formal-*.json`. Full original messages and 128-byte digests bind every checksum in `formal-full-checksums.json`.

| Clock | Reference Mean (us) | Candidate Mean (us) | Mean Reduction | Median Reduction |
| --- | ---: | ---: | ---: | ---: |
| Wall | {wall["installed"]["hash"]["mean_us"]:.9f} | {wall["candidate"]["hash"]["mean_us"]:.9f} | {wall["e2e_reduction_percent"]["mean"]:.4f}% | {wall["e2e_reduction_percent"]["median"]:.4f}% |
| CPU | {cpu["installed"]["hash"]["mean_us"]:.9f} | {cpu["candidate"]["hash"]["mean_us"]:.9f} | {cpu["e2e_reduction_percent"]["mean"]:.4f}% | {cpu["e2e_reduction_percent"]["median"]:.4f}% |

Gate: >=1% wall mean and median, positive CPU mean and median. Observed gate `{timing["parent_timing_gate"]}`.

## Correctness
4100 complete generated KAT records per side match byte-for-byte: 4097 messages of 0..4096 bits and three full 2^23-bit messages. The cache harness changes only large-message printing from abbreviated to full; original generated files are also retained. Exit 2 denotes NOKAT because official vector comparison was not requested.

{api["paired_exact_checks"]} direct API paired cases retain full messages, 128-byte digests, allocation bytes, exact return codes, guards, input immutability, offsets, negative/int-extreme runtime requests, all 165 DRNG state bytes and post-operation random bytes. The state is unchanged by each hash call. Independent Python integer arithmetic checks 300 PHO and full-permutation states plus {oracle["independent_complete_hash_cases"]} complete hashes including rate boundaries and extra padding. Full arithmetic input/output records are retained.

ASAN/UBSAN pass 65552 complete C-hash cases per side with offsets 0..7 and bit lengths 0..8193. Assembly is uninstrumented. Installed wrapper tests match 80 rejection cases, eight full successful outputs and three seed failures per side. Failure tests check exact status and unchanged buffers/lengths. The initial wrapper assertion expected -1 for NULL context; frozen source returns -7. That harness correction and failed attempt are archived.

## Build And Evidence
Reference: ordinary `build_ngcc.py`, jobs/workers 1, real CMake installation, installed module byte-identical to ordinary builder output. Candidate: unchanged `arm_optimization.py build`, parameter 1024 only, O2/jobs1. Compiler/link argv, receipts, source dependency closure, tool hashes, SDK identity, install manifest, dynamic library identities, disassembly, full command exits/stdout/stderr and frozen source snapshots are retained.

`promotion.patch` contains only the new 1024 glue/header and additive implementation configuration. Main repository was not edited; no commit, push, publication or spawned agents.

## Limits
""" + "\n".join("- " + item for item in limits) + "\n"
(L / "RESULT.md").write_text(report)
excluded = {"proof-manifest.json", "FINAL-BINDING.json", "seal-verification.json"}
excluded.update(name + suffix for name in ("seal", "patch-check", "final-audit")
                for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"))
proof = {}
for p in L.rglob("*"):
    if not p.is_file():
        continue
    relative = str(p.relative_to(L))
    if relative in excluded:
        continue
    if p.parent == L and p.suffix in (".json", ".md", ".py", ".c", ".patch", ".stdout", ".stderr"):
        proof[relative] = sha(p)
    elif relative.startswith(("proof-source/", "timing-source/", "kat-installed/", "kat-candidate/",
                              "complete-kat-installed/", "complete-kat-candidate/", "attempt-history/")):
        proof[relative] = sha(p)
    elif relative in ("installed/build/build.json", "installed/build/hash-33.build.log",
                      "candidate/build/hash-33.build.json", "candidate/build/hash-33.build.log"):
        proof[relative] = sha(p)
write(L / "proof-manifest.json", {"schema": 1, "files": proof, "excluded_finalization": sorted(excluded),
    "binary_identities": {**libraries, "runner": {"path": str(L / "timing-runner"), "sha256": sha(L / "timing-runner")}},
    "archive_retained_and_bound": True})
names = ("result.json", "RESULT.md", "promotion.patch", "source-manifest.json", "proof-manifest.json")
write(L / "FINAL-BINDING.json", {"schema": 1, "decision": decision, "baseline_head": HEAD,
    "files": {name: sha(L / name) for name in names}})
print(json.dumps({"decision": decision, "complete_kat_records_per_side": 4100,
                  "source_snapshots": len(files), "proof_files": len(proof)}))
