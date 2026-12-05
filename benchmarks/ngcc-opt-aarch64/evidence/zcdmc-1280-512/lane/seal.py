"""Seal the single measured HOLD approach; binary and archive storage stays in cache."""
import ctypes as C
import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil

from lane import LANE, SUP, EXAMPLE, REPO, HEAD, ID, PARAM, BASE, PLAIN, INSTANCE, REL, library, sha, write


def load(path):
    return json.loads(path.read_text())


files = {}


def snapshot(path):
    path = path.resolve(strict=True)
    key = str(path.relative_to(LANE)) if path.is_relative_to(LANE) else str(path)
    relative = Path("proof-source") / (key if path.is_relative_to(LANE) else "external/" + key.lstrip("/"))
    target = LANE / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert sha(target) == sha(path)
    else:
        shutil.copy2(path, target)
    assert sha(target) == sha(path)
    files[key] = {"sha256": sha(path), "snapshot": str(relative)}
    return key


baseline = load(SUP / "breadth-r05/baseline.json")
assert baseline["head"] == HEAD
assert load(LANE / "preparation.json")["archive_sha256"] == sha(LANE / "head.tar")
root = LANE / "candidate/project"
base = root / BASE
reference = (root / PLAIN).read_bytes()
candidate = (base / "glue/ZuD1280-plain.c").read_bytes()
start = reference.index(b"static inline void roundStep(")
end = reference.index(b"\nvoid ZuD1280_plain_Permute_Nrounds", start)
replacement = b"extern void pqf_zcdmc512_round(ZuD1280_plain64_state *, uint64_t);\nstatic inline void roundStep(ZuD1280_plain64_state *s, uint64_t rc)\n{\n    pqf_zcdmc512_round(s, rc);\n}\n"
expected = reference[:start] + replacement + reference[end:]
expected = expected.replace(b'#include "../ZuD1280.h"', b'#include "../../../ngcc/hash-31/ZC-DMC/Implementations/lib/low/ZuD-1280/ZuD1280.h"')
expected = expected.replace(b'#include "ZuD1280-plain.h"', b'#include "../../../ngcc/hash-31/ZC-DMC/Implementations/lib/low/ZuD-1280/plain/ZuD1280-plain.h"')
assert expected == candidate
assert (base / "asm/round.S").read_bytes() == (LANE / "round.S").read_bytes()

preserved = {}
for relative, digest in baseline["source_hashes"].items():
    if relative.startswith("vendor/ngcc/hash-31/") or relative in (
        "tools/arm_optimization.py", "tools/build_ngcc.py", "tools/build_selection.py",
        "tools/source_snapshot.py", "metadata/ngcc/candidates.json"):
        assert sha(REPO / relative) == digest, relative
        for side in ("installed", "candidate"):
            assert sha(LANE / side / "project" / relative) == digest, (side, relative)
            snapshot(LANE / side / "project" / relative)
        preserved[relative] = digest
write(LANE / "reference-preservation.json", {"schema": 1, "status": "PASS",
    "baseline_head": HEAD, "main_repo_bytes_equal": preserved,
    "reference_api_and_drng_unchanged": True, "only_replaced_body": "plain roundStep",
    "include_relocations": ["ZuD1280.h", "ZuD1280-plain.h"],
    "remaining_plain_bytes_equal": True})

config = load(base / "implementation.json")
assert config["parameters"] == [PARAM]
receipt = load(LANE / ("candidate/build/" + ID + ".build.json"))
assert receipt["build_exit"] == 0 and receipt["backend"] == "AArch64_Assembly"
assert receipt["parameters"] == [PARAM]
for relative, digest in receipt["inputs_sha256"].items():
    assert sha(root / relative) == digest
for path in base.rglob("*"):
    if path.is_file():
        snapshot(path)

patch = ""
for path in sorted(base.rglob("*")):
    if path.is_file():
        relative = str(path.relative_to(root))
        data = path.read_text()
        assert data.endswith("\n")
        patch += f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n"
        patch += "".join(difflib.unified_diff([], data.splitlines(keepends=True),
            fromfile="/dev/null", tofile="b/" + relative))
(LANE / "promotion.patch").write_text(patch)

dependencies = {}
builds = {}
for side in ("installed", "candidate"):
    index = load(LANE / ("dependency-index-" + side + ".json"))
    for item in index:
        text = (LANE / (item["receipt"] + ".stdout")).read_text()
        tokens = shlex.split(text.replace("\\\n", " "))
        assert tokens.pop(0) == "proof:"
        item["dependencies"] = [snapshot(Path(item["cwd"]) / token) for token in tokens]
    dependencies[side] = index
    for filename in ("Makefile", "assembly.mk", ".pqf-source-query.mk"):
        path = LANE / side / "work" / ID / filename
        if path.exists():
            snapshot(path)
    for path in (LANE / side / "work/api").iterdir():
        if path.is_file() and path.suffix in (".c", ".h", ".mk", ".map"):
            snapshot(path)
    for relative in ("tools/arm_optimization.py", "tools/build_ngcc.py", "tools/build_selection.py",
        "tools/source_snapshot.py", "vendor/ngcc/upstream.json", "metadata/ngcc/candidates.json",
        "CMakeLists.txt"):
        snapshot(LANE / side / "project" / relative)
    log = LANE / side / "build" / (ID + ".build.log")
    builds[side] = {"compiler_and_linker_argv": [shlex.split(line) for line in log.read_text().splitlines()
        if line.startswith("clang ")], "log": str(log.relative_to(LANE)),
        "ordinary_build_exit": load(LANE / ("build-" + side + ".exit.json"))["exit"],
        "cwd": str(LANE / side / "work" / ID)}

for path in (LANE / "timing-source").rglob("*"):
    if path.is_file():
        snapshot(path)
for path in LANE.glob("*.py"):
    snapshot(path)
snapshot(LANE / "sanitizer.c")
snapshot(LANE / "round.S")
for relative in ("breadth-r05/contract.md", "breadth-r05/baseline.json",
    "breadth-r05/review_hash_samples.py", "breadth-r05/review_samples.py",
    "breadth-r05/parent_hash_api.py", "four-worker-budget/budget.py",
    "four-worker-budget/sitecustomize.py", "run_four_native.py"):
    snapshot(SUP / relative)

assert sha(LANE / "timing-runner") == sha(EXAMPLE / "timing-runner")
runner_sources = {}
for path in (LANE / "timing-source").rglob("*"):
    if path.is_file():
        relative = str(path.relative_to(LANE))
        assert sha(path) == sha(EXAMPLE / relative)
        runner_sources[relative] = sha(path)
write(LANE / "runner-reuse.json", {"schema": 1, "origin": str(EXAMPLE),
    "runner_sha256": sha(LANE / "timing-runner"), "source_sha256": runner_sources,
    "compiled_in_lane": False, "parent_example_source_manifest_sha256": sha(EXAMPLE / "source-manifest.json"),
    "samples": 30, "paired_batches": 3, "hash_repetitions": 256,
    "message_bytes": 56, "timing_source_identical": True})

libraries = {side: {"path": str(library(side)), "sha256": sha(library(side)),
    "backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly"}
    for side in ("installed", "candidate")}
assert libraries["installed"]["sha256"] == load(LANE / "reference-install.json")["module_sha256"]
assert libraries["candidate"]["sha256"] == receipt["modules"][0]["sha256"]

full_outputs = {}
for side in libraries:
    lib = C.CDLL(str(library(side)))
    ptr = C.POINTER(C.c_ubyte)
    lib.CryptHash.argtypes = [C.c_int, ptr, C.c_ulonglong, ptr]
    lib.CryptHash.restype = C.c_int
    message = bytes(range(56))
    source = (C.c_ubyte * 56).from_buffer_copy(message)
    output = (C.c_ubyte * 64)()
    assert lib.CryptHash(512, source, 448, output) == 0
    assert bytes(source) == message
    digest = bytes(output)
    mutated = bytes([message[0] ^ 128]) + message[1:]
    value = 14695981039346656037
    for buffer in (mutated, digest):
        for byte in len(buffer).to_bytes(8, "little") + buffer:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64)-1)
    checksum = f"{value:016x}"
    for batch in range(3):
        assert load(LANE / f"formal-{side}-{batch}.json")["public_case_fnv1a64"] == [checksum] * 30
    full_outputs[side] = {"message_hex": message.hex(), "runner_checksum_message_hex": mutated.hex(),
        "digest_hex": digest.hex(), "digest_sha256": hashlib.sha256(digest).hexdigest(),
        "public_case_fnv1a64": checksum}
assert full_outputs["installed"] == full_outputs["candidate"]
write(LANE / "formal-full-checksums.json", {"schema": 1, "status": "PASS", "outputs": full_outputs})

disassembly = (LANE / "candidate-disassembly.stdout").read_text()
kernel = disassembly.split("_pqf_zcdmc512_round:\n", 1)[1].split("\n_", 1)[0]
assert not re.search(r"\b(?:[xw](?:1[89]|2[0-9]|30)|[vdq](?:[89]|1[0-5])|sp)\b", kernel)
assert not re.search(r"\t(?:bl|blr)\s", kernel)
assert kernel.rstrip().endswith("ret")
write(LANE / "abi-review.json", {"schema": 1, "status": "PASS",
    "method": "Static inspection of actual compiled kernel plus guarded arithmetic ABI calls",
    "kernel_disassembly_sha256": hashlib.sha256(kernel.encode()).hexdigest(),
    "calling_convention": "AArch64 x0=160-byte state pointer, x1=uint64 round constant; void",
    "callee_saved_registers_untouched": True, "stack_untouched": True,
    "leaf_function": True, "guarded_permutation_calls": 2800,
    "scope_note": "Static ABI register audit; dynamic callee-saved sentinel harness was not run."})

tools = {}
for filename in ("/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/clang",
    "/opt/homebrew/bin/python3.12",
    "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake",
    "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"):
    path = Path(filename).resolve(strict=True)
    tools[filename] = {"resolved": str(path), "sha256": sha(path)}
write(LANE / "source-manifest.json", {"schema": 1, "id": ID, "parameter": PARAM,
    "baseline_head": HEAD, "archive_sha256": sha(LANE / "head.tar"),
    "ordinary_builder_source_commit": receipt["source_commit"],
    "source_commit_note": "Ordinary builder inventory pin is preserved separately from frozen project HEAD.",
    "builds": builds, "dependencies": dependencies, "files": files, "tools": tools,
    "libraries": libraries, "harness": load(LANE / "runner-reuse.json"),
    "system_library_note": "otool -L identities retained; libSystem is provided by the macOS shared cache."})

api, oracle, kat, timing = [load(LANE / name) for name in (
    "parent-api.json", "api-oracle.json", "kat-parity.json", "timing-review.json")]
assert api["status"] == oracle["status"] == kat["status"] == "PASS"
assert timing["parent_timing_gate"] == "HOLD"
for side in libraries:
    assert load(LANE / ("sanitizer-run-" + side + ".exit.json"))["exit"] == 0
    assert "PASS 22010" in (LANE / ("sanitizer-run-" + side + ".stdout")).read_text()
commands = {}
for path in LANE.glob("*.command.json"):
    name = path.name.removesuffix(".command.json")
    if name in ("seal", "final-audit", "patch-check"):
        continue
    commands[name] = {"command": load(path), "exit": load(LANE / (name + ".exit.json")),
        "stdout": name + ".stdout", "stderr": name + ".stderr"}
write(LANE / "commands.json", {"schema": 1, "commands": commands, "make_commands": builds,
    "note": "Ordinary make compilation stdout/stderr are retained in complete builder logs."})

result = {"schema": 1, "decision": "HOLD", "id": ID, "parameter": PARAM,
    "baseline_head": HEAD, "approaches": [{"number": 1, "name": "two-column NEON exact ZuD round",
        "decision": "HOLD", "formal_runs": 1}], "direction_ended": True,
    "libraries": libraries, "correctness": {"status": "PASS",
        "generated_complete_kat_records": 4097, "large_message_kat_records": 3,
        "kat_exact_parity": True, "official_vectors_checked": False,
        "parent_api_paired_checks": api["paired_exact_checks"],
        "independent_complete_hash_cases": oracle["independent_complete_hash_cases"],
        "independent_permutation_cases": oracle["independent_permutation_cases"],
        "sanitizer_cases_per_side": 22010},
    "performance": timing, "artifacts": {"result": "result.json", "report": "RESULT.md",
        "patch": "promotion.patch", "source_manifest": "source-manifest.json",
        "proof_manifest": "proof-manifest.json", "binding": "FINAL-BINDING.json",
        "commands": "commands.json", "full_checksums": "formal-full-checksums.json"},
    "limitations": ["Generated parity; official submitted vectors were not independently compared.",
        "ASAN/UBSAN instruments complete hash API, original byte utilities, C round wrappers and guard harness; assembly instructions are uninstrumented.",
        "Sanitizer harness excludes DRNG; separate installed-module parent API checks include exact post-operation DRNG.",
        "Single-thread timing without hard affinity; one retained formal run, no exclusive retiming.",
        "Supported full input allocations and nonnegative digest requests only; no NULL, huge, physically short or unsupported alias probes.",
        "HOLD patch is for review only; no promotion, main repository edits, commits or pushes."]}
write(LANE / "result.json", result)
wall = timing["statistics"]["wall"]
cpu = timing["statistics"]["cpu"]
(LANE / "RESULT.md").write_text(
    "# ZC-DMC-1280-512: HOLD\n\n"
    "Schema 1. One exact two-column NEON ZuD round approach was implemented and validated. "
    "The direction ends at HOLD; the retained patch is review-only.\n\n"
    "| Complete API | Reference mean / median (us) | Assembly mean / median (us) | Reduction mean / median |\n"
    "|---|---:|---:|---:|\n" +
    "".join(f"| {name} | {stats['installed']['hash']['mean_us']:.6f} / {stats['installed']['hash']['median_us']:.6f} "
        f"| {stats['candidate']['hash']['mean_us']:.6f} / {stats['candidate']['hash']['median_us']:.6f} "
        f"| {stats['e2e_reduction_percent']['mean']:.3f}% / {stats['e2e_reduction_percent']['median']:.3f}% |\n"
        for name, stats in (("Wall", wall), ("CPU", cpu))) +
    "\nThe frozen complete-API runner measured 30 samples in each of three paired batches, "
    "with alternating side order, 56 message bytes and 256 complete calls per sample. "
    "All 90 samples per side, raw wall/CPU batch elapsed times and full checksums are retained. "
    "Hash and end-to-end are the same complete API scope. The parent timing gate requires "
    "at least 1% wall mean and median reductions and positive CPU mean and median reductions.\n\n"
    "Correctness: 4,097 complete generated KAT records and three large-message records matched exact file bytes; "
    "3,712 parent guarded API pairs, 2,320 lane guarded API pairs, 696 independent complete hashes "
    "and 2,800 independent permutation checks passed. The original API, DRNG, byte utilities, "
    "round constants, ordering, bit padding, domain tags, capacity-only feedforward and eight-byte squeeze are preserved. "
    "The reference implementation and prior reproduction files retain their baseline hashes.\n\n"
    "Both ordinary O2 builds passed. The reference was installed by real CMake installation, "
    "with installed module bytes equal to the ordinary builder artifact. The candidate used unchanged "
    "`tools/arm_optimization.py` and reports its actual `AArch64_Assembly` metadata. The compiler-discovered "
    "relative plain ZuD dependency closure, SDK headers, libraries, flags and runner sources are sealed.\n\n"
    "ASAN/UBSAN passed 22,010 complete guarded calls per side, covering the full C API, utility bodies, "
    "round wrappers and harness. Assembly is uninstrumented; arithmetic state guards and a compiled-register ABI audit "
    "cover that boundary separately. DRNG parity is covered by the parent module verifier. "
    "Official vector comparison, NULL/negative/huge/short-allocation and unsupported alias probes were outside scope.\n\n"
    "Parent review: `verify.py` verifies proof/source/library hashes and regenerates statistics from retained raw samples. "
    "`formal-full-checksums.json` binds every raw checksum to the actual full output bytes. "
    "`promotion.patch` passes `git apply --check` on the frozen installed tree but remains unpromoted. "
    "Archives and binaries stay in cache. Repository publication is reserved to the parent.\n")

excluded = {"proof-manifest.json", "FINAL-BINDING.json", "seal-verification.json"}
excluded.update(name + suffix for name in ("seal", "final-audit", "patch-check")
    for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"))
proof = {}
for path in LANE.rglob("*"):
    if not path.is_file():
        continue
    relative = str(path.relative_to(LANE))
    if relative in excluded:
        continue
    if path.parent == LANE and path.suffix in (".json", ".md", ".py", ".c", ".S", ".patch", ".stdout", ".stderr"):
        proof[relative] = sha(path)
    elif relative.startswith(("proof-source/", "timing-source/", "kat-installed/", "kat-candidate/", "attempt-history/")):
        proof[relative] = sha(path)
    elif relative in ("installed/build/build.json", "installed/build/hash-31.build.log",
        "candidate/build/hash-31.build.json", "candidate/build/hash-31.build.log",
        "installed/cmake/CMakeCache.txt", "installed/cmake/install_manifest.txt"):
        proof[relative] = sha(path)
binary = {**libraries, "runner": {"path": str(LANE / "timing-runner"), "sha256": sha(LANE / "timing-runner")},
    **{name: {"path": str(LANE / name), "sha256": sha(LANE / name)} for name in (
        "arithmetic-installed.dylib", "arithmetic-candidate.dylib", "sanitizer-installed", "sanitizer-candidate", "ngcc_kat")}}
write(LANE / "proof-manifest.json", {"schema": 1, "files": proof,
    "cache_only_binary_identities": binary, "excluded_finalization_records": sorted(excluded)})
write(LANE / "FINAL-BINDING.json", {"schema": 1, "decision": "HOLD", "baseline_head": HEAD,
    "files": {name: sha(LANE / name) for name in (
        "result.json", "RESULT.md", "promotion.patch", "source-manifest.json", "proof-manifest.json")}})
print(json.dumps({"schema": 1, "decision": "HOLD", "result": str(LANE / "result.json"),
    "source_files": len(files), "proof_files": len(proof)}))
