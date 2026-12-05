import hashlib
import json
from pathlib import Path
import shutil
import statistics
import tarfile

L = Path(__file__).resolve().parent
HEAD = "bd54c62f9d3e8eed481ceee80d114abef4a7d232"

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def load(p):
    return json.loads(p.read_text())

def save(p, d):
    p.write_text(json.dumps(d, indent=2) + "\n")

def identity(p):
    return {"path": str(p.relative_to(L)), "sha256": sha(p), "bytes": p.stat().st_size}

def normalized(text, side):
    return text.replace(str(L/side/"project"), "$PROJECT").replace(str(L/side/"work"), "$WORK")

summary = load(L/"formal-summary.json")
correct = load(L/"correctness.json")
e2e = summary["gains"]["e2e"]
assert e2e["wall_mean_reduction_pct"] >= 1 and e2e["wall_median_reduction_pct"] >= 1
assert e2e["cpu_mean_reduction_pct"] > 0 and e2e["cpu_median_reduction_pct"] > 0
assert correct["complete_generated_kat_exact"] and correct["records_per_side"] == 100

builds = {s: load(L/s/"build/kem-39.build.json") for s in ("installed", "candidate")}
for key in ("compile_flags", "cxxflags", "assembly_flags"):
    assert normalized(builds["installed"][key], "installed") == normalized(builds["candidate"][key], "candidate")

exports = {}
imports = {}
for side in builds:
    exports[side] = sorted(" ".join(line.split()[-2:]) for line in (L/f"exports-{side}.log").read_text().splitlines())
    imports[side] = sorted((L/f"imports-{side}.log").read_text().splitlines())
assert exports["installed"] == exports["candidate"]
assert imports["installed"] == imports["candidate"]
assert not any("pqf_weaver128_scalar_ntt" in x for x in exports["candidate"])
save(L/"abi.json", {"same_export_names_and_types": True, "exports": exports["installed"],
                   "same_imports": True, "imports": imports["installed"],
                   "candidate_hidden_reference_ntt": True,
                   "module_dependencies": ["libSystem.B.dylib"],
                   "runner_dependencies": ["libcrypto.3.dylib", "libSystem.B.dylib"]})

changed = ["vendor/ngcc-opt-aarch64/kem-39/implementation.json",
           "vendor/ngcc-opt-aarch64/kem-39/ntt128.c"]
installed_config = load(L/"installed/project"/changed[0])
candidate_config = load(L/"candidate/project"/changed[0])
expected_config = json.loads(json.dumps(installed_config))
expected_config["overrides"]["WeaverKEM-128"]["replace"]["ntt.c"] = "ntt128.c"
assert candidate_config == expected_config
assert candidate_config["required_features"] == ["AdvSIMD", "FEAT_SHA3"]
assert builds["candidate"]["host"]["features"]["AdvSIMD"] == "1"
assert builds["candidate"]["host"]["features"]["FEAT_SHA3"] == "1"

reference = {}
overlay_changes = []
with tarfile.open(L/"head.tar") as tar:
    for member in tar:
        if not member.isfile():
            continue
        name = member.name
        if name.startswith("vendor/ngcc/"):
            original = tar.extractfile(member).read()
            digest = hashlib.sha256(original).hexdigest()
            for side in builds:
                assert sha(L/side/"project"/name) == digest, name
            reference[name] = digest
        elif name.startswith("vendor/ngcc-opt-aarch64/"):
            original = tar.extractfile(member).read()
            assert (L/"installed/project"/name).read_bytes() == original
            if (L/"candidate/project"/name).read_bytes() != original:
                overlay_changes.append(name)
assert overlay_changes == [changed[0]], overlay_changes
save(L/"reference-integrity.json", {
    "baseline_head": HEAD, "archive": identity(L/"head.tar"),
    "all_vendor_ngcc_archive_files_exact_both_projects": True,
    "reference_file_count": len(reference), "files_sha256": reference,
    "existing_overlay_changes": overlay_changes, "new_overlay_files": [changed[1]]})

source = {}
for side in builds:
    entries = []
    dep_rows = load(L/side/"source-dependencies.json")
    assert len(dep_rows) == 18
    dependencies = sorted({p for row in dep_rows for p in row["resolved_dependencies"]})
    for value in dependencies:
        p = Path(value)
        if p.is_relative_to(L):
            rel = str(p.relative_to(L))
        else:
            rel = "external/" + str(p).lstrip("/")
        dest = L/"proof-source"/side/rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dest)
        assert sha(p) == sha(dest)
        entries.append({"original_path": value, "snapshot": identity(dest)})
    module = L/side/"build/modules/kem-39/lib/libWeaverKEM-128.so"
    assert sha(module) == builds[side]["modules"][0]["sha256"]
    source[side] = {
        "module": identity(module),
        "ordinary_builder": identity(L/side/"project/tools/arm_optimization.py"),
        "build_receipt": identity(L/side/"build/kem-39.build.json"),
        "build_stdout_stderr": identity(L/side/"build/kem-39.build.log"),
        "expanded_mapping": identity(L/side/"expanded-mapping.mk"),
        "compiler_expanded_dependencies": identity(L/side/"source-dependencies.json"),
        "normalized_flags": {k: normalized(builds[side][k], side)
                             for k in ("compile_flags", "cxxflags", "assembly_flags")},
        "input_snapshots": entries,
        "overlay_inputs": builds[side]["inputs_sha256"],
    }
    for rel, digest in builds[side]["inputs_sha256"].items():
        assert sha(L/side/"project"/rel) == digest
        assert sha(Path(builds[side]["source_snapshot"])/rel) == digest

patch = "*** Begin Patch\n"
patch += "*** Update File: " + changed[0] + "\n"
patch += '@@\n         "drng.c": "drng_asm.c",\n-        "auxfunc.c": "auxfunc_asm.c"\n'
patch += '+        "auxfunc.c": "auxfunc_asm.c",\n+        "ntt.c": "ntt128.c"\n'
patch += "*** Add File: " + changed[1] + "\n"
patch += "".join("+"+line+"\n" for line in (L/"candidate/project"/changed[1]).read_text().splitlines())
patch += "*** End Patch\n"
(L/"promotion.patch").write_text(patch)

raw = []
batches = []
for batch in range(3):
    pair = {}
    for side in builds:
        p = L/f"formal-{side}-{batch}.json"
        d = load(p)
        assert d["samples"] == 30 and len(d["measurements"]) == 30 and len(d["cpu_measurements"]) == 30
        pair[side] = d
        raw.append(identity(p))
    assert pair["installed"]["public_case_fnv1a64"] == pair["candidate"]["public_case_fnv1a64"]
    result = {"batch": batch, "order": ["installed", "candidate"] if batch % 2 == 0 else ["candidate", "installed"]}
    for field in ("measurements", "cpu_measurements"):
        values = {s: [sum(r[o] for o in ("keygen", "encaps", "decaps")) for r in pair[s][field]] for s in builds}
        result[field] = {
            "mean_reduction_pct": 100 * (1 - statistics.mean(values["candidate"]) / statistics.mean(values["installed"])),
            "median_reduction_pct": 100 * (1 - statistics.median(values["candidate"]) / statistics.median(values["installed"])),
            "per_side": {s: {"mean_ns": statistics.mean(values[s]), "median_ns": statistics.median(values[s])} for s in builds}}
    batches.append(result)
save(L/"formal-batches.json", batches)

compiler = Path((L/"compiler-path.log").read_text().strip())
external = [compiler, Path("/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib").resolve()]
external_identities = [{"path": str(p), "sha256": sha(p), "bytes": p.stat().st_size} for p in external]
runner_files = [identity(p) for p in sorted((L/"timing-source").rglob("*")) if p.is_file()]
harness_source = [identity(L/name) for name in ("api-parity.c", "oracle.c", "check.py", "summary.py", "driver.py", "finish.py")]
for name in ("ngcc_kat.c", "drng.c", "drng.h", "link_kem.h", "link_common.h"):
    harness_source.append(identity(L/"installed/project/vendor/ngcc/api"/name))
save(L/"source-proof-manifest.json", {
    "baseline_head": HEAD, "candidate": "kem-39", "parameter": "WeaverKEM-128",
    "approaches": 1, "scope": changed, "source": source,
    "reference_integrity": identity(L/"reference-integrity.json"),
    "normalized_flags_equal": True, "abi": identity(L/"abi.json"),
    "runner": identity(L/"timing-runner"), "frozen_runner_source": runner_files,
    "runner_origin": "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/greatwall128f-breadth-r02",
    "runner_checksum_scope": "FNV1a64 lengths and bytes of pk, fixed 56-byte message, empty sig, ct; excludes sk/ss",
    "harness_sources": harness_source,
    "harness_binaries": [identity(L/n) for n in ("ngcc_kat", "api-parity", "oracle", "oracle-sanitized")],
    "external_binary_identities": external_identities,
    "full_generated_kat": [identity(L/f"kat-{s}/KAT_KEM_WeaverKEM-128.txt") for s in builds],
    "direct_exact_api_evidence": identity(L/"api-cases.bin"),
    "correctness": identity(L/"correctness.json"), "formal_raw": raw,
    "formal_summary": identity(L/"formal-summary.json"), "formal_batches": identity(L/"formal-batches.json"),
    "patch": identity(L/"promotion.patch"),
    "promotion_preimages": [{"path": changed[0], "sha256": sha(L/"installed/project"/changed[0])},
                            {"path": changed[1], "state": "absent"}],
    "promotion_postimages": [{"path": r, "sha256": sha(L/"candidate/project"/r)} for r in changed],
    "feature_admission": "Existing candidate-global AdvSIMD and FEAT_SHA3 admission unchanged; no new AES/PMULL",
})

receipts = {}
for p in sorted(L.iterdir()):
    if p.is_file() and p.name.endswith((".command.json", ".exit.json", ".log")):
        if p.name.startswith("final-artifacts."):
            continue
        receipts[p.name] = identity(p)
save(L/"proof-manifest.json", {
    "source_proof": identity(L/"source-proof-manifest.json"),
    "completed_command_exit_stdout_stderr_artifacts": receipts,
    "active_finalizer_receipts": "final-artifacts.command.json/log/exit.json retained separately; not read while active",
    "retained_bookkeeping_issue": "First dependency collection asserted 17 instead of actual 18 units after all installed queries succeeded. Corrected expected count and reused existing successful query receipts; no tests or timing rerun.",
})
save(L/"result.json", {
    "status": "PROMOTE", "baseline_head": HEAD, "id": "kem-39", "parameter": "WeaverKEM-128",
    "reason": "Single parameter-local forward NTT overlay passes all exact correctness checks and the formal aggregate wall median AND mean >=1% gate with positive CPU evidence.",
    "approaches": 1, "formal_samples_per_side": 90, "formal_paired_batches": 3,
    "batch_samples": 30, "message_bytes": 56, "math_threads": 1, "build_jobs": 1,
    "seed_schedule": "original-48-byte-sample-index-v1",
    "statistics": summary["statistics"], "gains": summary["gains"],
    "correctness": correct, "source_proof_manifest": identity(L/"source-proof-manifest.json"),
    "proof_manifest": identity(L/"proof-manifest.json"), "promotion_patch": identity(L/"promotion.patch"),
    "report": "RESULT.md", "frozen_libraries": {s: source[s]["module"] for s in builds},
    "formal_raw": raw,
    "limitations": [
        "Generated installed/candidate KAT parity, not official matching-vector verification (NOKAT exit2).",
        "ASan+UBSan cover arithmetic harness/overlay/reference reduction only, not complete KEM or SM3 assembly.",
        "No NULL or physically short-buffer tests; installed API ignores supplied input lengths.",
        "No injected allocation failure; crypto_kem_dec return0 implicit rejection is the tested installed contract.",
        "Single-threaded macOS, no hard CPU affinity; shared admitted-worker load and timer quantization remain.",
        "Timing checksum excludes sk/ss; direct exact API cases and full KAT files bind these secret bytes.",
        "Acceptance uses all 90 actual per-sample E2E sums, no sample exclusion or rerun.",
        "Builder feature admission is candidate-global; unchanged for other Weaver parameters.",
    ],
})
print("SEALED PROMOTE", HEAD)
print("E2E wall mean/median reduction", e2e["wall_mean_reduction_pct"], e2e["wall_median_reduction_pct"])
print("Source proof", sha(L/"source-proof-manifest.json"))
