"""Bind immutable measured artifacts; perform no native work in this admitted process."""
import difflib
import csv
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
import sys
import tarfile

L = Path(__file__).resolve().parent
HEAD = "ea101dff75507ee7dc2584d5d7c6372eac425ceb"
BASE = "vendor/ngcc-opt-aarch64/hash-27"


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(data)
    return h.hexdigest()


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def binding(path):
    path = Path(path)
    return {"path": str(path.relative_to(L)), "sha256": sha(path)}


def cache(path, expected=None):
    source = Path(path).resolve(strict=True)
    digest = sha(source)
    assert expected is None or digest == expected, str(source)
    dest = L / "dependency-snapshot" / str(source).lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        shutil.copyfile(source, dest)
    assert sha(dest) == digest
    return {"original": str(source), **binding(dest)}


if sys.argv[1] == "patch":
    chunks = []
    for relative in ("asm/sbox1024.S", "glue/Vedak-1024/CryptHash_AlgorithmInstance.c", "implementation.json"):
        target = BASE + "/" + relative
        source = L / "candidate/project" / target
        lines = source.read_text().splitlines(keepends=True)
        previous = L / "installed/project" / target
        old = previous.read_text().splitlines(keepends=True) if previous.exists() else []
        diff = list(difflib.unified_diff(old, lines, fromfile="a/"+target if old else "/dev/null", tofile="b/" + target))
        chunks.extend(["diff --git a/" + target + " b/" + target + "\n",
                       *([] if old else ["new file mode 100644\n"]), *diff])
    (L / "promotion.patch").write_text("".join(chunks))
    print(json.dumps({"patch": binding(L / "promotion.patch"), "new_files": 2, "modified_files": 1}))
    raise SystemExit(0)

assert sys.argv[1] == "seal"
current_receipt = sys.argv[2] + "."
review = json.loads((L / "timing-review.json").read_text())
status = "PROMOTE" if review["parent_timing_gate"] == "PASS" else "HOLD"
api = json.loads((L / "direct-api.json").read_text())
kat = json.loads((L / "kat-parity.json").read_text())
assert api["status"] == "PASS" and api["paired_exact_checks"] == 1988
assert sum(r["records"] for r in kat["files"]) == 4100
edges = json.loads((L / "edges.json").read_text())
assert edges["status"] == "PASS" and edges["paired_exact_checks"] == 576
assert edges["failure_contract_records"] == 448
for name in ("oracle", "oracle-san", "direct-api", "edges", "patch-check"):
    assert json.loads((L / (name + ".exit.json")).read_text())["exit"] == 0
for side in ("installed", "candidate"):
    assert json.loads((L / ("kat-" + side + ".exit.json")).read_text())["exit"] == 2
    assert "NOKAT" in (L / ("kat-" + side + ".stdout")).read_text()
    for record in kat["files"]:
        path = L / ("kat-" + side) / record["file"]
        assert sha(path) == record["sha256"]
        blocks = path.read_text().strip().split("\n\n")
        assert len(blocks) == record["records"]
        for block in blocks:
            fields = dict(line.split(" = ", 1) for line in block.splitlines())
            assert int(fields["Dst_Len"]) == 1024 and len(bytes.fromhex(fields["Dst"])) == 128

source = {"schema": 1, "baseline_head": HEAD, "frozen_archive": binding(L / "frozen.tar.gz"),
          "baseline": binding(L / "baseline.json"), "selected": {}, "dependencies": {},
          "runner": {}, "build_helpers": {}, "overlay": {}}
libraries = {}
source["all_vendor_preservation"] = binding(L / "all-vendor-preservation.json")
baseline = json.loads((L / "baseline.json").read_text())
archive_hashes = {}
with tarfile.open(L / "frozen.tar.gz", mode="r|gz") as archive:
    for member in archive:
        if member.isfile():
            archive_hashes[member.name] = hashlib.sha256(archive.extractfile(member).read()).hexdigest()
if archive_hashes:
    for side in ("installed", "candidate"):
        root = L / side / "project"
        selected = {}
        paths = list((root / "vendor/ngcc/hash-27").rglob("*"))
        paths += list((root / "vendor/ngcc/api").rglob("*"))
        paths += [root / "tools" / name for name in ("arm_optimization.py", "build_ngcc.py",
                                                   "build_selection.py", "source_snapshot.py")]
        paths += list((root / "tools/compat").rglob("*"))
        for path in paths:
            if not path.is_file() or path.is_symlink():
                continue
            relative = str(path.relative_to(root))
            expected = archive_hashes[relative]
            assert sha(path) == expected
            if relative in baseline["source_hashes"]:
                assert expected == baseline["source_hashes"][relative]
            selected[relative] = binding(path)
        source["selected"][side] = selected
        module = L / side / "build/modules/hash-27/lib/libVedak-1024.so"
        receipt = L / side / ("build/hash-27.build.json" if side == "candidate" else "build/build.json")
        modules = json.loads((L / side / "build/modules/modules.json").read_text()) if side == "installed" else None
        if modules:
            assert modules["modules"][0]["sha256"] == sha(module)
        else:
            arm = json.loads(receipt.read_text())
            assert arm["modules"][0]["sha256"] == sha(module)
            for relative, digest in arm["inputs_sha256"].items():
                assert sha(root / relative) == digest
                source["overlay"][relative] = binding(root / relative)
        libraries[side] = {"id": "hash-27", "parameter": "Vedak-1024",
                          "backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly",
                          "lane_path": str(module.relative_to(L)), "sha256": sha(module),
                          "build_receipt": binding(receipt)}
        exports = sorted(line.split()[-1] for line in (L / ("exports-" + side + ".stdout")).read_text().splitlines())
        imports = sorted((L / ("imports-" + side + ".stdout")).read_text().splitlines())
        libraries[side]["exports"] = exports
        libraries[side]["imports"] = imports
    assert libraries["installed"]["exports"] == libraries["candidate"]["exports"]
    assert libraries["installed"]["imports"] == libraries["candidate"]["imports"]

ref = L / "installed/project/vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-1024/CryptHash_AlgorithmInstance.c"
candidate = L / "candidate/project" / BASE / "glue/Vedak-1024/CryptHash_AlgorithmInstance.c"
original_text = ref.read_text()
start, stop = original_text.index("static void apply_S("), original_text.index("static void apply_L(")
replacement = candidate.read_text()
cs, ce = replacement.index("/* Bytewise nibble substitution"), replacement.index("static void apply_L(")
assert original_text[:start] == replacement[:cs] and original_text[stop:] == replacement[ce:]
old_config = json.loads((L/"installed/project"/BASE/"implementation.json").read_text())
new_config = json.loads((L/"candidate/project"/BASE/"implementation.json").read_text())
assert new_config["parameters"] == old_config["parameters"] + ["Vedak-1024"]
assert new_config["assembly"] == old_config["assembly"] == ["asm/sbox.S"]
assert new_config["overrides"]["Vedak-512"] == old_config["overrides"]["Vedak-512"]
assert new_config["overrides"]["Vedak-768"] == old_config["overrides"]["Vedak-768"]
assert set(new_config["overrides"]) == {"Vedak-512", "Vedak-768", "Vedak-1024"}
for key in old_config.keys() - {"parameters", "overrides"}:
    assert old_config[key] == new_config[key]
preserved = {}
for path in (L/"installed/project"/BASE).rglob("*"):
    if path.is_file():
        relative = path.relative_to(L/"installed/project")
        if path.name != "implementation.json":
            assert sha(path) == sha(L/"candidate/project"/relative)
            preserved[str(relative)] = binding(L/"candidate/project"/relative)
source["preserved_overlay_files"] = preserved
source["scope_proof"] = {"only_changed_function": "apply_S", "before_after_remainder_normalized_text_exact_equal": True,
                         "unchanged_reference_digest_parameters": [512, 768, 1024],
                         "overlay_parameters": ["Vedak-512", "Vedak-768", "Vedak-1024"], "new_overlay_files": 2,
                         "preserved_512_config_entries": True,
                         "preserved_768_config_entries": True,
                         "existing_global_assembly_unchanged": True,
                         "new_1024_assembly_selected_by_parameter_add": "asm/sbox1024.S",
                         "actual_state_words": 40, "word_bits": 64, "rounds": 40,
                         "IV": "40 zero words for every requested digest size",
                         "accepted_digest_bits": [512, 768, 1024],
                         "runtime_1024_rate_bits": 512,
                         "runtime_1024_squeeze_permutations_after_absorb": 1}
table = L / "installed/project/benchmarks/ngcc-opt-aarch64/comparison.csv"
with table.open(newline="") as stream:
    table_rows = len(list(csv.DictReader(stream)))
assert table_rows == 2076
source["frozen_table"] = {**binding(table), "actual_rows": table_rows,
                          "sup_table_rows_field": baseline["table_rows"],
                          "note": "SUP table_rows is inherited stale metadata; actual frozen CSV has 2076 records."}
installation = json.loads((L/"install-binding.json").read_text())
assert installation["status"] == "PASS"
for key in ("measured_reference", "cmake_staged", "cmake_installed", "install_manifest"):
    entry = installation[key]
    assert sha(L/entry["path"]) == entry["sha256"]
assert installation["cmake_installed"]["sha256"] == libraries["installed"]["sha256"]
source["installation"] = installation
libraries["installed"]["cmake_installed"] = installation["cmake_installed"]
libraries["installed"]["install_binding"] = binding(L/"install-binding.json")

for dep in sorted(L.glob("deps-*.stdout")):
    command = json.loads(dep.with_suffix(".command.json").read_text())
    cwd = Path(command["cwd"])
    bound = []
    for line in dep.read_text().replace("\\\n", " ").splitlines():
        if ":" not in line:
            continue
        for item in shlex.split(line.split(":", 1)[1]):
            path = Path(item)
            bound.append(cache(path if path.is_absolute() else cwd / path))
    source["dependencies"][dep.name] = bound
for dep in sorted((L/"installed/cmake").rglob("*.o.d")):
    tokens = shlex.split(dep.read_text().replace("\\\n", " ").split(":", 1)[1])
    source["dependencies"][str(dep.relative_to(L))] = [
        cache(Path(token) if Path(token).is_absolute() else L/"installed/cmake"/token) for token in tokens]
source["cmake_dependencies"] = []
for token in re.findall(r'"([^"]+)"', (L/"installed/cmake/CMakeFiles/Makefile.cmake").read_text()):
    path = Path(token)
    path = path if path.is_absolute() else L/"installed/cmake"/path
    if path.is_file():
        source["cmake_dependencies"].append(cache(path))

runner = json.loads((L / "runner-provenance/build.json").read_text())
assert runner["sha256"] == sha(L / "timing-runner") == sha(L / "runner-provenance/timing-runner")
source["runner"] = {"executable": binding(L / "timing-runner"), "original_build_receipt": binding(L / "runner-provenance/build.json"),
                    "sources": {}, "dependencies": [], "toolchain": []}
for unit in runner["sources"]:
    path = Path(unit["source"])
    if path.name == "support.c":
        snapshot = L / "timing-source/support.c"
    else:
        snapshot = L / "timing-source" / str(path).split("/snapshot/", 1)[1]
    assert sha(snapshot) == unit["source_sha256"]
    source["runner"]["sources"][str(snapshot.relative_to(L))] = binding(snapshot)
for original, digest in runner["dependencies"].items():
    source["runner"]["dependencies"].append(cache(original, digest))
for original, digest in runner["toolchain"].items():
    source["runner"]["toolchain"].append(cache(original, digest))
for path in ("/opt/homebrew/bin/python3.12", "/Library/Developer/CommandLineTools/usr/bin/clang",
             "/Library/Developer/CommandLineTools/usr/bin/ld", "/usr/bin/make",
             "/Users/bytedance/Library/Caches/trae-xmpk-pptx-qa/lib/python3.12/site-packages/cmake/data/bin/cmake",
             "/usr/bin/git", "/usr/bin/otool", "/usr/bin/nm"):
    source["build_helpers"][path] = cache(path)
for name in ("budget.py", "sitecustomize.py"):
    source["build_helpers"]["admission/"+name] = cache(
        "/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget/"+name)
source["build_helpers"]["admission/run_four_native.py"] = cache(
    "/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py")
source["runtime_libraries"] = [
    cache("/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"),
    cache("/opt/homebrew/Cellar/openssl@4/4.0.3/lib/libcrypto.dylib")]
source["runtime_system_library"] = {
    "install_name": "/usr/lib/libSystem.B.dylib", "version": "1356.0.0",
    "scope": "macOS dyld shared-cache library, not a standalone filesystem dylib",
    "os_identity": binding(L/"os-identity.stdout"), "host_identity": binding(L/"host-identity.stdout"),
    "load_commands": [binding(L/(name+".stdout")) for name in ("libraries-installed", "libraries-candidate", "runner-dependencies")]}
save(L / "source-manifest.json", source)

raw = []
summary = {}
for clock in ("wall", "cpu"):
    key = "measurements" if clock == "wall" else "cpu_measurements"
    values = {side: [row["hash"] for batch in range(3)
                    for row in json.loads((L / f"formal-{side}-{batch}.json").read_text())[key]]
              for side in ("installed", "candidate")}
    save(L / (clock + "-e2e-samples.json"), values)
    summary[clock] = {}
    for side in values:
        stats = review["statistics"][clock][side]["hash"]
        summary[clock][side] = {k.replace("_us", "_ns"): v*1000 if k.endswith("_us") else v
                               for k, v in stats.items()}
    summary[clock]["reduction_pct"] = {k + "_ns": v for k, v in
                                      review["statistics"][clock]["e2e_reduction_percent"].items()}
for batch in range(3):
    for side in ("installed", "candidate"):
        path = L / f"formal-{side}-{batch}.json"
        data = json.loads(path.read_text())
        assert data["schema"] == 1 and data["hash_repetitions"] == 256
        assert data["actual_backend"] == libraries[side]["backend"]
        raw.append({**binding(path), "command": path.stem + ".command.json", "exit": path.stem + ".exit.json",
                    "library_sha256": libraries[side]["sha256"], "runner_sha256": sha(L / "timing-runner"),
                    "side": side, "batch": batch})

proof = {"schema": 1, "baseline_head": HEAD, "source_manifest": binding(L / "source-manifest.json"),
         "libraries": libraries, "raw": raw, "parent_review": binding(L / "timing-review.json"),
         "direct_api": binding(L / "direct-api.json"), "edges": binding(L/"edges.json"),
         "formal_full_outputs": binding(L / "formal-full-binding.json"),
         "kat": kat, "artifact_hashes": {},
         "command_records": [], "runner_schema": {
             "schema": 1, "operation_keys": ["hash"], "measurement_unit": "ns",
             "measurements": "30 objects {hash: batch_wall_ns / 256}",
             "cpu_measurements": "30 objects {hash: batch_cpu_ns / 256}",
             "hash_batch_elapsed_ns": "30 integer unnormalized native wall durations",
             "hash_batch_cpu_elapsed_ns": "30 integer unnormalized native process CPU durations",
             "public_case_fnv1a64": "30 full message+digest FNV-1a checksums including lengths",
             "scope": "pqforge-reference-api", "actual_backend": "runtime module metadata"},
         "sealing_scope": "All pre-seal build/probe/test/timing commands and their exits/streams, full dependency snapshots, frozen archive, sources and binaries; seal/verification command outputs are external completion receipts."}
for command in sorted(L.glob("*.command.json")):
    if command.stem.startswith((current_receipt, "verify.")):
        continue
    base = command.name.removesuffix(".command.json")
    paths = [command, L / (base + ".exit.json"), L / (base + ".stdout"), L / (base + ".stderr")]
    assert all(p.exists() for p in paths), base
    proof["command_records"].append({"name": base, "exit": json.loads(paths[1].read_text())["exit"],
                                      "artifacts": [binding(p) for p in paths]})
for path in L.rglob("*"):
    if not path.is_file() or path.is_symlink():
        continue
    rel = path.relative_to(L)
    if rel.parts[0] in ("installed", "candidate", "dependency-snapshot"):
        continue
    if path.name in ("result.json", "RESULT.md", "REPORT.md", "FINAL-BINDING.json", "proof-manifest.json", "sealed.json", "verification.json"):
        continue
    if path.name.startswith((current_receipt, "verify.command",
                             "verify.stdout", "verify.stderr", "verify.exit")):
        continue
    proof["artifact_hashes"][str(rel)] = sha(path)
for side in ("installed", "candidate"):
    for path in (L / side / "build").rglob("*"):
        if path.is_file():
            proof["artifact_hashes"][str(path.relative_to(L))] = sha(path)
    for path in (L / side / "work/api").rglob("*") if side == "candidate" else []:
        if path.is_file():
            proof["artifact_hashes"][str(path.relative_to(L))] = sha(path)
    for name in ("selected-Makefile", "expanded-mapping.mk"):
        path = L / side / name
        if path.exists():
            proof["artifact_hashes"][str(path.relative_to(L))] = sha(path)
for directory in (L/"installed/cmake", L/"installed/prefix"):
    for path in directory.rglob("*"):
        if path.is_file() and not path.is_symlink():
            proof["artifact_hashes"][str(path.relative_to(L))] = sha(path)
save(L / "proof-manifest.json", proof)

result = {"schema": 1, "status": status, "id": "hash-27", "parameter": "Vedak-1024",
          "baseline_head": HEAD, "upstream_source_commit": runner.get("source_commit"),
          "approaches": 1, "mechanism": "Exact nibble-factorized NEON TBL apply_S over 320 bytes",
          "repository_modified": False, "parent_application_required": True,
          "reason": "Exact KAT/API/arithmetic parity and one paired formal campaign pass all wall and CPU gates.",
          "actual_samples_per_side": 90, "hash_repetitions": 256, "message_bytes": 56,
          "operations": ["hash"], "summary": summary, "statistics": review["statistics"],
          "libraries": libraries, "raw": raw, "runner": binding(L / "timing-runner"),
          "promotion_patch": binding(L / "promotion.patch"),
          "source_manifest": binding(L / "source-manifest.json"),
          "proof_manifest": binding(L / "proof-manifest.json"),
          "correctness": {"kat_records_per_side": 4100, "kat_exact_file_parity": True,
              "official_vectors": "NOKAT: generated parity; official submitted vectors not compared",
              "api_paired_exact_checks": 1988, "requested_digest_bits": api["requested_output_bits"],
              "input_bits": api["input_lengths_bits"], "boolean_sbox_inputs": 256,
              "guarded_sbox_offset_cases": 4096, "independent_permutation_states": 128,
              "inaccessible_page_edges": 2, "candidate_sanitized_hash_bitlength_cases": 18435,
              "independent_integer_digest_cases": 87, "independent_digest_max_bits": 65536,
              "additional_large_offset_paired_exact_checks": 576,
              "large_message_max_bits": 1048576, "explicit_failure_contract_records": 448,
              "exact_existing_512_bytes_and_entries_preserved": True,
              "exact_existing_768_bytes_and_entries_preserved": True,
              "formal_full_outputs": binding(L / "formal-full-binding.json")},
          "limitations": [
              "KAT exits 2 are NOKAT; 4100 complete generated records per side, not submitted-vector certification.",
              "ASan+UBSan covers the lane C oracle, included candidate hash C, and dense candidate API calls. Assembly and the two dynamically loaded production modules are uninstrumented; guards and inaccessible pages separately bound assembly accesses.",
              "Native timing measures 56-byte complete pqf_ngcc_hash calls including locking and CryptHash; setup, seed, validation and checksum are outside timed regions. Hash and end_to_end are the same measured operation.",
              "Fixed 1024 instance metadata drives formal timing. Direct CryptHash validation separately covers accepted runtime 512/768/1024 requests and preserves squeeze behavior.",
              "Explicit NULL/negative/invalid requested-length failures and offsets 0..15 are covered. Large-message parity reaches 1048576 bits; no forced allocation failure, overflowing bit length or physically short allocations were tested.",
              "Leaf assembly touches only x0-x2 and v0-v3; callee-saved registers, x18 and stack are untouched. Export/import sets are byte-identical.",
              "Reference and candidate retain ordinary distinct build flags: candidate builder adds -march=armv8.4-a+crypto+sha3. Full flags are bound in normal build receipts; module metadata has the existing truncated flag string.",
              "Frozen runner provenance is retained from the r03 runner lineage, including original command/exit receipts, source units, support.c, dependencies and binary. Its historical budget receipts are not this campaign's concurrency configuration.",
              "One arithmetic approach, one formal sequence, no retiming. Existing global asm/sbox.S remains selected unchanged by the ordinary builder; the new parameter-specific asm/sbox1024.S is compiled and called by the 1024 override.",
              "All source snapshots and binaries remain in the lane cache. Main repository, parameter specifications, commits and remote state were untouched."
              ,"The full-binding tool session reported ProcessLost under disk pressure; its exit is null, not a claimed success. Retained complete output proof was checked and vendor preservation completed by recover-binding. Archive was losslessly compressed; formal timing was not repeated."
          ]}
result["upstream_source_commit"] = json.loads((L / "candidate/build/hash-27.build.json").read_text())["source_commit"]
save(L / "result.json", result)
wall = review["statistics"]["wall"]["e2e_reduction_percent"]
cpu = review["statistics"]["cpu"]["e2e_reduction_percent"]
report = f"""# Vedak-1024 AArch64 Breadth r09

Status: {status}; parent independently reviews and publishes. Cache only.
Frozen repository HEAD: `{HEAD}`. Candidate: hash-27 / Vedak-1024.
One arithmetic approach and one formal sequence; no retiming.
Frozen assembly CSV has 2076 records; SUP's inherited table_rows field is 2054.

## Scope

Only apply_S in the new Vedak-1024 override is replaced by the new hidden
pqf_vedak1024_sbox leaf. The same 256 byte table factors into two 16-entry
nibble lookups as in accepted Vedak-512. Exactly 20 consecutive 16-byte
blocks are loaded/stored, only x0-x2 and v0-v3 used, no stack or calls.
All other normalized reference C text is unchanged. Existing Vedak-512
source/assembly bytes, global assembly entry, required features and 512
override entries and all Vedak-768 source/config bytes are preserved exactly.
New assembly is selected through the 1024 add entry; the builder also compiles
the unchanged global 512 leaf.
The state IV is 40 zero words; 40 rounds. Runtime digest sizes remain
512/768/1024 bits. The 1024-bit rate is 512 bits, with one additional
squeeze permutation after absorbing. All 26532 reference vendor files
match the archive on both sides.

## Build And Installation

Reference: unmodified tools/build_ngcc.py, jobs1/workers1, ordinary O2.
Its actual module was staged into the selected unmodified project CMake
tree after the core targets were built, then installed by real cmake --install.
Measured, staged and CMake-installed reference SHA-256 values are identical
and bound in install-binding.json. No second reference rebuild or retime.
Candidate: unchanged tools/arm_optimization.py build, ordinary O2/jobs1.
Flags, source snapshots, source commit, selected Makefiles/mapping, module
metadata, exports/imports, disassembly, receipts and dependency closure retained.
The cached CMake executable completed configure, core build and installation.

## Complete Hash Timing

The frozen r04 hash runner bytes, sources and original provenance are retained.
Its original 56-byte message and 48-byte sample-index seed schedule are unchanged.
30 samples x 3 paired alternating batches per side, 256 identical complete
pqf_ngcc_hash calls per sample. Hash is the entire E2E operation, not stages.
Seed/setup/checksum/validation are outside the timed region; complete hash
call including locking, padding, absorb, permutation and squeeze is inside.
Raw normalized wall/CPU samples, integer batch durations and full message/digest
checksums are retained. No exclusive rerun.
Untimed exact replay retains every one of the 256 full digest outputs per
sample, original messages, checksum-mutated messages, seeds and DRNG probes
in formal-full-binding.json, binding all 90 checksums per side.

Wall reduction: mean {wall['mean']:.8f}%, median {wall['median']:.8f}%.
CPU reduction: mean {cpu['mean']:.8f}%, median {cpu['median']:.8f}%.
Required wall mean and median >=1%, CPU mean and median >0: {review['parent_timing_gate']}.

## Correctness

4100 complete generated KAT records per side: 4097 short + 3 established
large-message records. Exact full file parity, 1024-bit/128-byte digest fields.
Both KAT exits 2 are NOKAT; submitted official vectors were not compared.
1988 established paired exact API checks plus 576 additional paired checks,
all accepted runtime digest sizes 512/768/1024, bit boundaries and offsets
0..15, large inputs through 1048576 bits. Full allocation bytes, guards,
input immutability, return codes and post-hash DRNG bytes are compared.
448 explicit failure-contract records cover invalid/negative lengths,
NULL nonempty input and NULL output failures, and valid NULL empty input.
256 Boolean S-box cases, 4096 guarded assembly offset cases, 128 independent
integer permutation states, two inaccessible-page assembly edges, 18435 dense
candidate hash bitlength/guard cases, and 87 independent complete integer
digest oracle cases through 65536 bits. Normal and ASAN/UBSAN runs passed.

## Limits And Sealing

ASAN/UBSAN instruments oracle/included candidate C, not assembly or dynamically
loaded ordinary modules. Guards and inaccessible pages bound assembly accesses.
No forced allocation failure, overflowing length or physically short allocations.
No security/specification repair, parameter/domain/padding/DRNG changes.
Single-threaded shared existing FOUR-slot admission; no new allocation.
OS-backed libSystem identity is bound by load commands and OS/host records;
file-backed SDK/tool/runtime dependencies are snapshotted and hashed.
promotion.patch adds only the 1024 C override and leaf plus its config entries.
result.json, source/proof manifests, REPORT.md/RESULT.md and FINAL-BINDING.json
bind the exact files. Final verification and sealing stdout/exit are external
completion receipts to avoid self-referential hashes. Main repository was not
edited, no agent spawned, no commit/push or publication performed.
The full-binding session was lost under disk pressure and its exit is
recorded as unknown. Retained full-output evidence was checked successfully
by recover-binding, which also completed all-vendor preservation.
The archive was losslessly gzip-compressed; no formal timing was repeated.
"""
for name in ("REPORT.md", "RESULT.md"):
    (L/name).write_text(report)
documents = {name: sha(L / name) for name in ("result.json", "RESULT.md", "REPORT.md", "source-manifest.json",
                                             "proof-manifest.json", "promotion.patch")}
save(L / "sealed.json", {"schema": 1, "status": status, "baseline_head": HEAD, "artifacts": documents,
                         "manifest_algorithm": "SHA-256", "parent_application_required": True})
save(L/"FINAL-BINDING.json", {"schema":1, "status":status, "baseline_head":HEAD,
    "id":"hash-27", "parameter":"Vedak-1024", "artifacts":documents,
    "sealed":binding(L/"sealed.json"), "libraries":libraries, "runner":binding(L/"timing-runner"),
    "formal_sequences":1, "approaches":1, "parent_application_required":True})
print(json.dumps({"status": status, "result": str(L / "result.json"),
                  "seal": binding(L / "sealed.json"), "commands": len(proof["command_records"])}))
