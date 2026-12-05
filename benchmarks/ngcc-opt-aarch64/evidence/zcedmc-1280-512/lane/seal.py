"""Seal exact source, ordinary builds, correctness and one paired timing run."""
import ctypes as C
import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil

from lane import HEAD, ID, PARAM, LOW, REF, OPT, LANE, REPO, SUP, library, optimized_source, sha, write


def load(path):
    return json.loads(path.read_text())


files = {}
dependencies = {}


def snapshot(path):
    path = path.resolve(strict=True)
    key = str(path.relative_to(LANE)) if path.is_relative_to(LANE) else str(path)
    dest = LANE / "proof-source" / (key if path.is_relative_to(LANE) else "external/" + key.lstrip("/"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists() or sha(dest) != sha(path):
        if dest.exists():
            dest.unlink()
        shutil.copy2(path, dest)
    assert sha(dest) == sha(path)
    files[key] = {"sha256": sha(path), "snapshot": str(dest.relative_to(LANE))}
    return key


baseline = load(SUP / "breadth-r05/baseline.json")
preparation = load(LANE / "preparation.json")
assert baseline["head"] == preparation["head"] == HEAD
candidate = LANE / "candidate/project"
installed = LANE / "installed/project"
base = candidate / OPT
assert (base / "glue/plain/ZuD1280-plain.c").read_bytes() == optimized_source(candidate)
for name in ("plain/ZuD1280-plain.h", "ZuD1280.h"):
    assert (base / "glue" / name).read_bytes() == (candidate / LOW / name).read_bytes()
assert (base / "asm/rounds.S").read_bytes() == (LANE / "rounds.S").read_bytes()
config = load(base / "implementation.json")
assert config["parameters"] == [PARAM]
assert config["assembly"] == ["asm/rounds.S"]
assert config["overrides"] == {PARAM: {"replace": {"ZuD1280-plain.c": "glue/plain/ZuD1280-plain.c"}}}
receipt = load(LANE / "candidate/build/hash-32.build.json")
assert receipt["parameters"] == [PARAM] and receipt["backend"] == "AArch64_Assembly" and receipt["build_exit"] == 0
for relative, digest in receipt["inputs_sha256"].items():
    assert sha(candidate / relative) == digest
    assert sha(Path(receipt["source_snapshot"]) / relative) == digest
ref_receipt = load(LANE / "installed/build/build.json")
assert ref_receipt["selection"] == load(LANE / "installed/selection.json")
assert len(ref_receipt["candidates"]) == 1 and ref_receipt["candidates"][0]["build_exit"] == 0
assert ref_receipt["cflags"].startswith("-O2 ")
assert receipt["compile_flags"].startswith("-O2 ") and receipt["assembly_flags"].startswith("-O2 ")

# Verify all frozen hash-32 bytes, including the prior reproduction/verification files.
unchanged = {}
for p in sorted((installed / "vendor/ngcc/hash-32").rglob("*")):
    if not p.is_file():
        continue
    relative = str(p.relative_to(installed))
    assert p.read_bytes() == (candidate / relative).read_bytes()
    unchanged[relative] = sha(p)
    if p.suffix in (".c", ".h", ".py", ".sh") or p.name == "Makefile":
        snapshot(p)
for relative, digest in baseline.get("reference_hashes", {}).items():
    assert sha(installed / relative) == sha(candidate / relative) == digest
    assert sha(REPO / relative) == digest
for relative, digest in unchanged.items():
    assert sha(REPO / relative) == digest
write(LANE / "frozen-reference-verification.json", {
    "schema": 1, "status": "PASS", "hash32_all_files": unchanged,
    "main_repo_reference_hashes": baseline["reference_hashes"],
    "all_hash32_bytes_identical_to_frozen_archive_and_main_repo": True,
    "main_repo_status_unchanged": (LANE / "initial-repo-status.stdout").read_bytes() == (LANE / "final-repo-status.stdout").read_bytes()})

patch = ""
for path in sorted(base.rglob("*")):
    if not path.is_file():
        continue
    snapshot(path)
    relative = str(path.relative_to(candidate))
    data = path.read_text(encoding="ascii")
    assert data.endswith("\n")
    patch += f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n"
    patch += "".join(difflib.unified_diff([], data.splitlines(keepends=True),
        fromfile="/dev/null", tofile="b/" + relative))
(LANE / "promotion.patch").write_text(patch)

for side in ("installed", "candidate", "harness"):
    selected = []
    for item in load(LANE / ("dependency-index-" + side + ".json")):
        text = (LANE / (item["receipt"] + ".stdout")).read_text().replace("\\\n", " ")
        names = shlex.split(text)
        assert names.pop(0) == "proof:"
        item["dependencies"] = [snapshot(Path(item["cwd"]) / name) for name in names]
        selected.append(item)
    dependencies[side] = selected
for side in ("installed", "candidate"):
    for p in (LANE / side / "work/api").iterdir():
        if p.is_file() and p.suffix in (".c", ".h", ".mk", ".map"):
            snapshot(p)
    for name in ("Makefile", "assembly.mk", ".pqf-source-query.mk"):
        p = LANE / side / "work/hash-32" / name
        if p.is_file():
            snapshot(p)
    for relative in ("tools/arm_optimization.py", "tools/build_ngcc.py", "tools/build_selection.py",
                     "tools/source_snapshot.py", "vendor/ngcc/upstream.json", "metadata/ngcc/candidates.json"):
        assert (installed / relative).read_bytes() == (candidate / relative).read_bytes()
        snapshot(LANE / side / "project" / relative)
for p in (LANE / "timing-source").rglob("*"):
    if p.is_file():
        snapshot(p)
for name in ("baseline.json", "contract.md", "parent_hash_api.py", "parent_zc_oracle.py", "review_hash_samples.py", "review_samples.py"):
    snapshot(SUP / "breadth-r05" / name)
for name in ("four-worker-budget/budget.py", "four-worker-budget/sitecustomize.py", "run_four_native.py"):
    snapshot(SUP / name)
for p in LANE.iterdir():
    if p.is_file() and p.suffix in (".py", ".c", ".S"):
        snapshot(p)

prior = Path(preparation["runner_origin"])
prior_manifest = load(prior / "source-manifest.json")
assert sha(prior / "source-manifest.json") == preparation["prior_source_manifest_sha256"]
assert sha(LANE / "timing-runner") == prior_manifest["harness"]["harness"]["runner_sha256"]
for relative, digest in preparation["runner_sources"].items():
    assert sha(LANE / relative) == sha(prior / relative) == digest
harness = {"runner_sha256": sha(LANE / "timing-runner"),
    "runner_sources": preparation["runner_sources"], "origin": str(prior),
    "prior_source_manifest_sha256": preparation["prior_source_manifest_sha256"],
    "prior_provenance": prior_manifest["harness"], "compiled_in_this_lane": False,
    "repetitions": 256, "samples_per_batch": 30, "paired_batches": 3,
    "batch_order": [["installed", "candidate"], ["candidate", "installed"], ["installed", "candidate"]],
    "raw_wall_key": "hash_batch_elapsed_ns", "raw_cpu_key": "hash_batch_cpu_elapsed_ns",
    "normalized_wall_key": "measurements", "normalized_cpu_key": "cpu_measurements",
    "checksum_key": "public_case_fnv1a64"}
write(LANE / "runner-reuse.json", harness)

libraries = {side: {"path": str(library(side)), "sha256": sha(library(side)),
    "backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly"}
    for side in ("installed", "candidate")}
assert libraries["installed"]["sha256"] == load(LANE / "reference-install.json")["module_sha256"]
assert libraries["candidate"]["sha256"] == receipt["modules"][0]["sha256"]
full_outputs = {}
for side in libraries:
    lib = C.CDLL(str(library(side)), mode=C.RTLD_LOCAL)
    lib.CryptHash.argtypes = [C.c_int, C.POINTER(C.c_ubyte), C.c_ulonglong, C.POINTER(C.c_ubyte)]
    lib.CryptHash.restype = C.c_int
    message = bytes(range(56))
    source, output = (C.c_ubyte * 56).from_buffer_copy(message), (C.c_ubyte * 64)()
    assert lib.CryptHash(512, source, 448, output) == 0 and bytes(source) == message
    digest = bytes(output)
    value = 14695981039346656037
    for buffer in (bytes([message[0] ^ 128]) + message[1:], digest):
        for byte in len(buffer).to_bytes(8, "little") + buffer:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
    checksum = f"{value:016x}"
    for batch in range(3):
        assert load(LANE / f"formal-{side}-{batch}.json")["public_case_fnv1a64"] == [checksum] * 30
    full_outputs[side] = {"message_hex": message.hex(), "digest_hex": digest.hex(),
        "digest_sha256": hashlib.sha256(digest).hexdigest(), "public_case_fnv1a64": checksum}
assert full_outputs["installed"] == full_outputs["candidate"]
write(LANE / "formal-full-checksums.json", {"schema": 1, "status": "PASS", "outputs": full_outputs})

builds = {}
for side in libraries:
    path = LANE / side / "build/hash-32.build.log"
    builds[side] = {"compiler_and_linker_argv": [shlex.split(line) for line in path.read_text().splitlines() if line.startswith("clang ")],
        "cwd": str(LANE / side / "work/hash-32"), "log": str(path.relative_to(LANE)),
        "receipt": str((LANE / side / "build" / ("build.json" if side == "installed" else "hash-32.build.json")).relative_to(LANE))}
tools = {}
for name in ("/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/clang",
             "/opt/homebrew/bin/python3.12",
             "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake",
             "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"):
    path = Path(name).resolve(strict=True)
    tools[name] = {"resolved": str(path), "sha256": sha(path)}
core_libraries = {}
for path in (LANE / "installed/prefix/lib").rglob("*"):
    if path.is_file() and path.suffix in (".dylib", ".so"):
        core_libraries[str(path.relative_to(LANE))] = sha(path)
manifest = {"schema": 1, "id": ID, "parameter": PARAM, "baseline_head": HEAD,
    "archive_sha256": sha(LANE / "head.tar"), "builds": builds, "libraries": libraries,
    "installed_libraries": core_libraries, "harness": harness, "tools": tools,
    "dependencies": dependencies, "files": files,
    "api_and_drng_bytes_unchanged": True, "utility_bodies_and_constants_bytes_unchanged": True,
    "source_selection": "Actual Make-expanded relative ZuD1280 plain closure; only its permutation entry bodies are replaced.",
    "ABI": {"signature": "void(State *x0, const uint64_t *x1, unsigned w2)",
        "callee_saved": "x19-x28 saved/restored, x29/x30/x18 untouched, no SIMD registers used",
        "stack_bytes": 80, "stack_alignment": 16, "no_calls": True,
        "runtime_probe": "abi-run.stdout", "runtime_cases": 1300},
    "system_libraries": "otool identities retained; libSystem and SDK frameworks use the macOS shared cache."}
write(LANE / "source-manifest.json", manifest)

kat = {}
for left in sorted((LANE / "kat-installed").glob("*.txt")):
    right = LANE / "kat-candidate" / left.name
    assert left.read_bytes() == right.read_bytes()
    count = sum(line.startswith("Msg_Len = ") for line in left.read_text().splitlines())
    kat[left.name] = {"records": count, "bytes": left.stat().st_size, "sha256": sha(left),
        "exact_equal": True, "complete_message_records": left.name.startswith("KAT_2_12")}
complete = sum(v["records"] for v in kat.values() if v["complete_message_records"])
assert complete >= 100
write(LANE / "kat-parity.json", {"schema": 1, "status": "PASS", "files": kat,
    "generated_complete_records": complete, "official_vectors_checked": False,
    "generation_exits": {side: load(LANE / ("kat-" + side + ".exit.json")) for side in libraries},
    "note": "NOKAT/exit2 identifies generated files without submitted-vector comparison; generated files have exact byte parity."})
api, oracle, timing = [load(LANE / name) for name in ("parent-api.json", "arithmetic-oracle.json", "timing-review.json")]
assert api["status"] == oracle["status"] == "PASS"
parent_oracles = {side: load(LANE / ("parent-oracle-" + side + ".json")) for side in libraries}
assert all(v["status"] == "PASS" and v["checks"] == 300 for v in parent_oracles.values())
for side in libraries:
    assert load(LANE / ("sanitizer-run-" + side + ".exit.json"))["exit"] == 0
    assert "PASS 19567" in (LANE / ("sanitizer-run-" + side + ".stdout")).read_text()
assert (LANE / "sanitizer-run-installed.stdout").read_bytes() == (LANE / "sanitizer-run-candidate.stdout").read_bytes()
assert load(LANE / "abi-run.exit.json")["exit"] == 0
decision = "PROMOTE" if timing["parent_timing_gate"] == "PASS" else "HOLD"
commands = {}
excluded_final = {"seal", "final-audit", "patch-check"}
for p in LANE.glob("*.command.json"):
    name = p.name.removesuffix(".command.json")
    if name not in excluded_final:
        commands[name] = {"command": load(p), "exit": load(LANE / (name + ".exit.json")),
            "stdout": name + ".stdout", "stderr": name + ".stderr"}
write(LANE / "commands.json", {"schema": 1, "commands": commands,
    "make_compiler_commands": builds,
    "note": "Ordinary builder Make logs retain merged full compile and link outputs; direct test outputs are separate."})
correctness = {"status": "PASS", "generated_complete_kat_records": complete,
    "kat_exact_parity": True, "official_vectors_checked": False,
    "parent_api_paired_checks": api["paired_exact_checks"],
    "independent_permutation_cases": oracle["independent_permutation_cases"],
    "independent_complete_hash_cases": oracle["independent_complete_hash_cases"],
    "parent_independent_complete_hash_checks_per_library": 300,
    "sanitizer_cases_per_side": 19567, "ABI_cases": 1300}
result = {"schema": 1, "decision": decision, "id": ID, "parameter": PARAM, "baseline_head": HEAD,
    "approaches": [{"number": 1, "name": "scalar register-resident ZuD1280 permutation leaf",
        "decision": decision, "formal_runs": 1}],
    "libraries": libraries, "correctness": correctness, "performance": timing,
    "artifacts": {"report": "RESULT.md", "patch": "promotion.patch",
        "source_manifest": "source-manifest.json", "proof_manifest": "proof-manifest.json",
        "commands": "commands.json", "kat": "kat-parity.json", "full_checksums": "formal-full-checksums.json",
        "binding": "FINAL-BINDING.json", "frozen_reference": "frozen-reference-verification.json"},
    "limitations": ["Generated parity and independent models verified; submitted official vectors were not compared.",
        "ASAN/UBSAN instrument C API, utility and oracle/harness; assembly uses explicit guards and ABI probes.",
        "No NULL, negative, huge, short-buffer or unsupported alias tests; no specification changes.",
        "No hard CPU affinity; one formal paired timing run, all raw samples retained.",
        "Parent apply, independent rebuild, publication and commit remain pending."]}
write(LANE / "result.json", result)
wall = timing["statistics"]["wall"]
cpu = timing["statistics"]["cpu"]
report = f"""# ZC-EDMC-1280-512: {decision}

Frozen HEAD: `{HEAD}`. One scalar AArch64 arithmetic approach; ordinary `tools/arm_optimization.py` build. Only hash-32 / ZC-EDMC-1280-512 is selected.

The register-resident leaf preserves iota, five-lane chi, both rho steps and theta, all twelve constants and their ordering. Original C bytewise utilities, API, padding, domain, output selection and DRNG remain byte-identical. EDMC absorption is six rounds, old-capacity XOR, then six rounds; squeezing uses twelve rounds. Prior reference verification and reproduction files remain unchanged.

## Complete API Timing

56 message bytes, 256 complete calls per sample, 30 samples in each of three paired alternating-order batches. All 90 samples per side and native wall/CPU elapsed batches are retained. Hash and end-to-end describe the same complete API call.

| Clock | Reference Mean / Median (us) | Assembly Mean / Median (us) | Reduction Mean / Median |
|---|---:|---:|---:|
| Wall | {wall['installed']['hash']['mean_us']:.9f} / {wall['installed']['hash']['median_us']:.9f} | {wall['candidate']['hash']['mean_us']:.9f} / {wall['candidate']['hash']['median_us']:.9f} | {wall['e2e_reduction_percent']['mean']:.4f}% / {wall['e2e_reduction_percent']['median']:.4f}% |
| CPU | {cpu['installed']['hash']['mean_us']:.9f} / {cpu['installed']['hash']['median_us']:.9f} | {cpu['candidate']['hash']['mean_us']:.9f} / {cpu['candidate']['hash']['median_us']:.9f} | {cpu['e2e_reduction_percent']['mean']:.4f}% / {cpu['e2e_reduction_percent']['median']:.4f}% |

Parent `review_hash_samples.py` gate: {timing['parent_timing_gate']}. Full digest bytes and public checksums are bound in `formal-full-checksums.json`. No timing rerun.

## Correctness

{complete} complete generated KAT records plus three large-message records per side have exact file parity. NOKAT identifies the absence of submitted official-vector comparison. Parent guarded API checks: {api['paired_exact_checks']}, including supported bit/rate/squeeze edges, full output bytes, return codes, immutable input and post-operation DRNG.

Independent lane oracle: {oracle['independent_permutation_cases']} permutation cases and {oracle['independent_complete_hash_cases']} complete digests. Unmodified parent integer oracle: 300 complete digests per library. ASAN/UBSAN: 19,567 cases per side, identical full checksum, covering C API, portable utilities and harness/oracle. Assembly is checked with explicit state/output guards and 1,300 ABI probes.

## Review Artifacts

`result.json` schema 1 records decision, exact identity, baseline, approach, correctness, performance and artifact paths. `source-manifest.json` binds actual Make-selected dependencies, external headers, unchanged tools, compiler/linker argv, ordinary O2 flags, library hashes, ABI and frozen runner provenance. `proof-manifest.json` binds evidence bytes; `commands.json` retains commands, exits and complete stdout/stderr.

`promotion.patch` adds five overlay files only. Parent applies, independently rebuilds, publishes and commits. Main repository bytes and status remain unchanged. Binaries and complete archives remain in cache. Test scope excludes unsupported pointer/length/alias cases and uses no hard CPU affinity.
"""
(LANE / "RESULT.md").write_text(report)
proof_files = {}
excluded = {"proof-manifest.json", "FINAL-BINDING.json", "seal-verification.json"}
for name in excluded_final:
    excluded.update(name + suffix for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"))
for p in LANE.rglob("*"):
    if not p.is_file():
        continue
    relative = str(p.relative_to(LANE))
    if relative in excluded:
        continue
    if p.parent == LANE and p.suffix in (".json", ".md", ".py", ".S", ".c", ".patch", ".stdout", ".stderr"):
        proof_files[relative] = sha(p)
    elif relative.startswith(("proof-source/", "timing-source/", "kat-installed/", "kat-candidate/", "attempt-history/")):
        proof_files[relative] = sha(p)
    elif relative in ("installed/build/build.json", "installed/build/hash-32.build.log",
                      "candidate/build/hash-32.build.json", "candidate/build/hash-32.build.log",
                      "installed/cmake/CMakeCache.txt", "installed/cmake/install_manifest.txt"):
        proof_files[relative] = sha(p)
write(LANE / "proof-manifest.json", {"schema": 1, "hash_algorithm": "sha256", "files": proof_files,
    "excluded_finalization_records": sorted(excluded),
    "cache_only_binary_identities": {**libraries, "runner": {"path": str(LANE / "timing-runner"), "sha256": sha(LANE / "timing-runner")}},
    "archive": {"path": str(LANE / "head.tar"), "sha256": sha(LANE / "head.tar")}})
write(LANE / "FINAL-BINDING.json", {"schema": 1, "decision": decision, "baseline_head": HEAD,
    "files": {name: sha(LANE / name) for name in ("result.json", "RESULT.md", "promotion.patch", "source-manifest.json", "proof-manifest.json")}})
print(json.dumps({"decision": decision, "source_snapshot_files": len(files), "proof_files": len(proof_files), "kat_complete_records": complete}))
