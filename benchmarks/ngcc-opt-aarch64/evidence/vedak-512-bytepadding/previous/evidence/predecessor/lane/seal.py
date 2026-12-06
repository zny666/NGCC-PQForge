"""Bind immutable measured artifacts; perform no native work in this admitted process."""
import difflib
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import sys
import tarfile

L = Path(__file__).resolve().parent
HEAD = "408916e27cced1a6814ae0e7cb9815bef505b5f0"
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
    for relative in ("asm/sbox.S", "glue/Vedak-512/CryptHash_AlgorithmInstance.c", "implementation.json"):
        target = BASE + "/" + relative
        source = L / "candidate/project" / target
        lines = source.read_text().splitlines(keepends=True)
        diff = list(difflib.unified_diff([], lines, fromfile="/dev/null", tofile="b/" + target))
        chunks.extend(["diff --git a/" + target + " b/" + target + "\n", "new file mode 100644\n", *diff])
    (L / "promotion.patch").write_text("".join(chunks))
    print(json.dumps({"patch": binding(L / "promotion.patch"), "new_files": 3}))
    raise SystemExit(0)

assert sys.argv[1] == "seal"
current_receipt = sys.argv[2] + "."
review = json.loads((L / "timing-review.json").read_text())
assert review["parent_timing_gate"] == "PASS"
api = json.loads((L / "direct-api.json").read_text())
kat = json.loads((L / "kat-parity.json").read_text())
assert api["status"] == "PASS" and api["paired_exact_checks"] == 1988
assert sum(r["records"] for r in kat["files"]) == 4100
for name in ("oracle-r1", "oracle-san-r1", "direct-api", "patch-check"):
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
            assert int(fields["Dst_Len"]) == 512 and len(bytes.fromhex(fields["Dst"])) == 64

source = {"schema": 1, "baseline_head": HEAD, "frozen_archive": binding(L / "frozen.tar"),
          "baseline": binding(L / "baseline.json"), "selected": {}, "dependencies": {},
          "runner": {}, "build_helpers": {}, "overlay": {}}
libraries = {}
baseline = json.loads((L / "baseline.json").read_text())
with tarfile.open(L / "frozen.tar") as archive:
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
            expected = hashlib.sha256(archive.extractfile(relative).read()).hexdigest()
            assert sha(path) == expected
            if relative in baseline["source_hashes"]:
                assert expected == baseline["source_hashes"][relative]
            selected[relative] = binding(path)
        source["selected"][side] = selected
        module = L / side / "build/modules/hash-27/lib/libVedak-512.so"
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
        libraries[side] = {"id": "hash-27", "parameter": "Vedak-512",
                          "backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly",
                          "lane_path": str(module.relative_to(L)), "sha256": sha(module),
                          "build_receipt": binding(receipt)}
        exports = sorted(line.split()[-1] for line in (L / ("exports-" + side + ".stdout")).read_text().splitlines())
        imports = sorted((L / ("imports-" + side + ".stdout")).read_text().splitlines())
        libraries[side]["exports"] = exports
        libraries[side]["imports"] = imports
    assert libraries["installed"]["exports"] == libraries["candidate"]["exports"]
    assert libraries["installed"]["imports"] == libraries["candidate"]["imports"]

ref = L / "installed/project/vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-512/CryptHash_AlgorithmInstance.c"
candidate = L / "candidate/project" / BASE / "glue/Vedak-512/CryptHash_AlgorithmInstance.c"
original_text = ref.read_text()
start, stop = original_text.index("static void apply_S("), original_text.index("static void apply_L(")
replacement = candidate.read_text()
cs, ce = replacement.index("/* Bytewise nibble substitution"), replacement.index("static void apply_L(")
assert original_text[:start] == replacement[:cs] and original_text[stop:] == replacement[ce:]
source["scope_proof"] = {"only_changed_function": "apply_S", "before_after_remainder_exact_equal": True,
                         "unchanged_reference_digest_parameters": [512, 768, 1024],
                         "overlay_parameters": ["Vedak-512"], "new_overlay_files": 3}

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
             "/Library/Developer/CommandLineTools/usr/bin/ld"):
    source["build_helpers"][path] = cache(path)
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
         "direct_api": binding(L / "direct-api.json"), "kat": kat, "artifact_hashes": {},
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
    if path.name in ("result.json", "RESULT.md", "proof-manifest.json", "sealed.json", "verification.json"):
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
save(L / "proof-manifest.json", proof)

result = {"schema": 1, "status": "PROMOTE", "id": "hash-27", "parameter": "Vedak-512",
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
              "inaccessible_page_edges": 2, "candidate_sanitized_hash_bitlength_cases": 18435},
          "limitations": [
              "KAT exits 2 are NOKAT; 4100 complete generated records per side, not submitted-vector certification.",
              "ASan+UBSan covers the lane C oracle, included candidate hash C, and dense candidate API calls. Assembly and the two dynamically loaded production modules are uninstrumented; guards and inaccessible pages separately bound assembly accesses.",
              "Native timing measures 56-byte complete pqf_ngcc_hash calls including locking and CryptHash; setup, seed, validation and checksum are outside timed regions. Hash and end_to_end are the same measured operation.",
              "Fixed 512 instance metadata drives formal timing. Direct CryptHash validation separately covers accepted runtime 512/768/1024 requests and preserves squeeze behavior.",
              "The API header declares no alignment or disjointness requirement. C padding copies the whole input before output; this path is unchanged. Parent verifier uses full allocations and offsets 0/1/3/7; no NULL, negative, huge or physically short allocations were tested.",
              "Leaf assembly touches only x0-x2 and v0-v3; callee-saved registers, x18 and stack are untouched. Export/import sets are byte-identical.",
              "Reference and candidate retain ordinary distinct build flags: candidate builder adds -march=armv8.4-a+crypto+sha3. Full flags are bound in normal build receipts; module metadata has the existing truncated flag string.",
              "Frozen runner provenance is retained from the r03 runner lineage, including original command/exit receipts, source units, support.c, dependencies and binary. Its historical budget receipts are not this campaign's concurrency configuration.",
              "One initial oracle constant-transcription failure is preserved as oracle.stderr, oracle.exit.json, oracle-failed-first.c and original binaries. No candidate revision or second arithmetic approach.",
              "All source snapshots and binaries remain in the lane cache. Main repository, parameter specifications, commits and remote state were untouched."
          ]}
result["upstream_source_commit"] = json.loads((L / "candidate/build/hash-27.build.json").read_text())["source_commit"]
save(L / "result.json", result)
documents = {name: sha(L / name) for name in ("result.json", "RESULT.md", "source-manifest.json",
                                             "proof-manifest.json", "promotion.patch")}
save(L / "sealed.json", {"schema": 1, "status": "PROMOTE", "baseline_head": HEAD, "artifacts": documents,
                         "manifest_algorithm": "SHA-256", "parent_application_required": True})
print(json.dumps({"status": "PROMOTE", "result": str(L / "result.json"),
                  "seal": binding(L / "sealed.json"), "commands": len(proof["command_records"])}))
