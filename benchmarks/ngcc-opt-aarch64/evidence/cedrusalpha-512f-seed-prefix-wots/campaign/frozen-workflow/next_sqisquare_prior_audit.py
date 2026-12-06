"""Audit all completed original SQISign rows and preserve their raw bindings."""
import csv
import json
import math
from pathlib import Path
import statistics
from next_pair import H, R, save, sha

root = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/repo-compat/qualified-all/sign-25")
source, plan_path = root / "results.json", root / "plan.json"
data, plan = [json.loads(path.read_text()) for path in (source, plan_path)]
descriptor_path = R / "vendor/ngcc-opt-aarch64/sign-25/implementation.json"
descriptor = json.loads(descriptor_path.read_text())
assert data["status"] == "complete" and len(data["results"]) == 16
assert len(plan["profiles"]) == 16
assert {r["parameter"] for r in data["results"]} == set(descriptor["parameters"])
with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
    rows = [r for r in csv.DictReader(stream) if r["candidate_id"] == "sign-25"]
assert len(rows) == 64
audits = []
for record in data["results"]:
    parameter = record["parameter"]
    previous = [row for row in rows if row["parameter"] == parameter]
    assert len(previous) == 4
    profile = next(r for r in plan["profiles"] if r["parameter"] == parameter)
    arrays = {side: {"wall": [], "cpu": [], "cases": {}}
              for side in ("baseline", "optimized")}
    hashes = {}
    assert len(record["records"]) == 6
    for item in record["records"]:
        path = root / item["raw"]
        assert sha(path) == item["sha256"]
        raw = json.loads(path.read_text())
        assert raw["id"] == "sign-25" and raw["instance"] == parameter
        assert raw["samples"] == 30 and raw["worker_threads"] == 1
        assert raw["complete"] is True and raw["validation"] == "pass"
        assert raw["unit"] == "ns" and raw["message_bytes"] == 56
        assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
        side = item["kind"]
        assert raw["actual_backend"] == (
            "Reference_Implementation" if side == "baseline" else "AArch64_Assembly")
        values = arrays[side]
        assert item["batch"] not in values["cases"]
        values["cases"][item["batch"]] = raw["public_case_fnv1a64"]
        assert len(raw["public_case_fnv1a64"]) == 30
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            assert len(raw[key]) == 30
            assert all(set(s) == {"keygen", "sign", "verify"} and
                       all(math.isfinite(v) and v > 0 for v in s.values())
                       for s in raw[key])
            values[clock].extend(raw[key])
        hashes[str(path)] = sha(path)
    assert arrays["baseline"]["cases"] == arrays["optimized"]["cases"]
    assert set(arrays["baseline"]["cases"]) == {0, 1, 2}
    statistics_by_side = {}
    for side in arrays:
        statistics_by_side[side] = {}
        for clock in ("wall", "cpu"):
            statistics_by_side[side][clock] = {}
            for op in ("keygen", "sign", "verify", "end_to_end"):
                samples = [sum(s.values()) if op == "end_to_end" else s[op]
                           for s in arrays[side][clock]]
                assert len(samples) == 90
                statistics_by_side[side][clock][op] = dict(
                    mean_us=statistics.mean(samples) / 1000,
                    median_us=statistics.median(samples) / 1000)
    for row in previous:
        assert row["backend"] == "AArch64_Assembly" and row["samples"] == "90"
        stats = statistics_by_side["optimized"]["wall"][row["operation"]]
        for metric in ("mean_us", "median_us"):
            assert abs(stats[metric] - float(row[metric])) < 1.1e-6
    libraries = {}
    for side in ("baseline", "optimized"):
        path = Path(profile[side + "_path"])
        plan_digest = profile["baseline_sha256"] if side == "baseline" else profile["sha256"]
        assert sha(path) == plan_digest == record[side + "_sha256"]
        libraries[side] = dict(path=str(path), sha256=sha(path))
    audits.append(dict(parameter=parameter, previous_table_rows=previous,
                       raw_sha256=hashes, libraries=libraries,
                       public_case_fingerprints=arrays["baseline"]["cases"],
                       statistics=statistics_by_side))
output = H / "sqisquare-prior-evidence-audit.json"
assert not output.exists()
save(output, dict(status="PASS", profiles=16, previous_table_rows=64,
    original_results=str(source), original_results_sha256=sha(source),
    original_plan=str(plan_path), original_plan_sha256=sha(plan_path),
    descriptor_sha256=sha(descriptor_path), records=audits,
    samples_per_side_per_parameter=90, raw_records=96,
    all_four_operation_statistics_match=True,
    source_code_equivalence_not_inferred=True))
print("SQISQUARE ORIGINAL RAW AUDIT PASS", len(audits), 96, flush=True)
