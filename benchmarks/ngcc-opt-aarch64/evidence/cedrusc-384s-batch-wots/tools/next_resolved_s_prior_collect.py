"""Preserve the original single five-sample batch without relabeling it."""
import json
import statistics
from next_pair import sha


def collect(old_rows, lane):
    audit_path = lane / "prior-evidence-audit.json"
    audit = json.loads(audit_path.read_text())
    assert audit["status"] == "PASS" and old_rows == audit["previous_table_rows"]
    assert sha(audit["original_results"]) == audit["original_results_sha256"]
    from pathlib import Path
    files = {"previous/original-small-audit.json": audit_path.read_bytes(),
             "previous/original-results.json": Path(audit["original_results"]).read_bytes()}
    raw = {}
    for path, digest in audit["raw_sha256"].items():
        assert sha(path) == digest
        p = Path(path)
        value = json.loads(p.read_text())
        assert value["samples"] == 5
        assert len(value["measurements"]) == len(value["cpu_measurements"]) == 5
        assert value["validation"] == "pass" and value["complete"]
        raw[p.name] = value
        files["previous/raw/" + p.name] = p.read_bytes()
    assert set(raw) == {"baseline-0.json", "optimized-0.json"}
    assert raw["baseline-0.json"]["public_case_fnv1a64"] == raw["optimized-0.json"]["public_case_fnv1a64"]
    for row in old_rows:
        op = row["operation"]
        values = [sum(v.values()) if op == "end_to_end" else v[op]
                  for v in raw["optimized-0.json"]["measurements"]]
        assert int(row["samples"]) == 5
        assert abs(statistics.mean(values) / 1000 - float(row["mean_us"])) < 1.1e-6
        assert abs(statistics.median(values) / 1000 - float(row["median_us"])) < 1.1e-6
    files["previous/measurement-record.json"] = (json.dumps(dict(
        source=audit["original_results"], source_sha256=audit["original_results_sha256"],
        candidate_id="sign-21", parameter=audit["parameter"],
        samples_per_side=5, batches_per_side=1, all_public_fingerprints_paired=True,
        all_four_operation_wall_statistics_match=True, original_samples_preserved=True,
        audit_sha256=sha(audit_path)), indent=2) + "\n").encode()
    return files
