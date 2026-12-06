"""Independently audit the completed dry archive without rerunning it."""
import json
from pathlib import Path
from next_pair import H, save, sha

preflight_path = H/"sqisquare-prior-preservation-preflight.json"
prior_path = H/"sqisquare-prior-evidence-audit.json"
preflight, prior = [json.loads(p.read_text()) for p in (preflight_path, prior_path)]
assert preflight["status"] == prior["status"] == "PASS"
assert preflight["parameters"] == 16 and preflight["prior_raw_records"] == 96
assert preflight["prior_evidence_audit_sha256"] == sha(prior_path)
assert preflight["coordinator_sha256"] == sha(H/"next_sqisquare_prior_preservation_preflight.py")
assert preflight["archive_helper_sha256"] == sha(H/"next_sqisquare_release.py")
plan = json.loads(Path(prior["original_plan"]).read_text())
expected = {f"previous/{key}.json": sha(prior[key]) for key in ("original_plan", "original_results")}
for key in ("original_plan", "original_results"):
    assert expected[f"previous/{key}.json"] == prior[key+"_sha256"]
expected["previous/baseline-manifest.json"] = sha(plan["baseline_manifest"])
assert expected["previous/baseline-manifest.json"] == plan["baseline_manifest_sha256"]
source_count = 0
for index, (path, value) in enumerate(plan["build_reports_sha256"].items()):
    assert sha(path) == value
    expected[f"previous/build-{index}.json"] = value
    receipt = json.loads(Path(path).read_text())
    assert receipt["build_exit"] == 0
    for relative, source_sha in receipt["inputs_sha256"].items():
        assert sha(Path(receipt["source_snapshot"])/relative) == source_sha
        source_count += 1
assert source_count > 0
assert {r["parameter"] for r in preflight["records"]} == {r["parameter"] for r in prior["records"]}
raw_count = 0
for record in preflight["records"]:
    original = next(r for r in prior["records"] if r["parameter"] == record["parameter"])
    assert record["source_receipts_sha256"] == expected
    assert record["source_files"] == source_count
    assert record["current_library_sha256"] == original["libraries"]["optimized"]["sha256"]
    assert sha(original["libraries"]["optimized"]["path"]) == record["current_library_sha256"]
    raw = {"previous/raw/"+Path(path).name: value for path, value in original["raw_sha256"].items()}
    assert raw == record["raw_sha256"] and len(raw) == 6
    for path, value in original["raw_sha256"].items():
        assert sha(path) == value
        raw_count += 1
assert raw_count == 96
output = H/"sqisquare-completed-prior-preservation-audit.json"
assert not output.exists()
save(output, {"status": "PASS", "profiles": 16, "raw_records": raw_count,
    "original_source_files_per_archive": source_count,
    "dry_preflight_sha256": sha(preflight_path), "source_receipts_sha256": expected,
    "coordinator_sha256": sha(__file__), "no_dry_archive_rerun": True,
    "scope": "Completed dry-record hashes, actual original compiler snapshots and all96 raw files."})
print("SQISQUARE COMPLETED PRIOR RECEIPTS PASS", 16, raw_count, source_count, flush=True)
