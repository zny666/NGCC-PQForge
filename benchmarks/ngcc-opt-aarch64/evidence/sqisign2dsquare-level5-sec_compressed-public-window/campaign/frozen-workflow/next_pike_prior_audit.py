"""Verify original higher-level PIKE raw samples before any replacement trial."""
import csv
import json
from pathlib import Path
import statistics
from next_pair import H, R, save, sha

source = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/repo-compat/qualified-all/kem-31/results.json")
data = json.loads(source.read_text())
with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))
for level in (2, 3):
    parameter = f"NGCC-{level}"
    previous = [r for r in rows if (r["candidate_id"], r["parameter"]) == ("kem-31", parameter)]
    assert len(previous) == 4
    record = next(r for r in data["results"] if r["parameter"] == parameter and r["id"] == "kem-31")
    arrays = {side: {"wall": [], "cpu": [], "cases": {}} for side in ("baseline", "optimized")}
    hashes = {}
    assert len(record["records"]) == 6
    for item in record["records"]:
        path = source.parent / item["raw"]
        assert sha(path) == item["sha256"]
        raw = json.loads(path.read_text())
        assert raw["validation"] == "pass" and raw["complete"] is True
        assert raw["samples"] == 30 and raw["worker_threads"] == 1
        assert raw["id"] == "kem-31" and raw["instance"] == parameter
        values = arrays[item["kind"]]
        assert item["batch"] not in values["cases"]
        values["cases"][item["batch"]] = raw["public_case_fnv1a64"]
        assert len(raw["public_case_fnv1a64"]) == 30
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            assert len(raw[key]) == 30
            assert all(set(s) == {"keygen", "encaps", "decaps"} for s in raw[key])
            values[clock].extend(raw[key])
        hashes[str(path)] = sha(path)
    assert arrays["baseline"]["cases"] == arrays["optimized"]["cases"]
    assert set(arrays["baseline"]["cases"]) == {0, 1, 2}
    for row in previous:
        op = row["operation"]
        sample = [sum(s.values()) if op == "end_to_end" else s[op]
                  for s in arrays["optimized"]["wall"]]
        assert len(sample) == 90
        assert abs(statistics.mean(sample) / 1000 - float(row["mean_us"])) < 1.1e-6
        assert abs(statistics.median(sample) / 1000 - float(row["median_us"])) < 1.1e-6
    result = dict(status="PASS", level=level, parameter=parameter,
        previous_table_rows=previous, original_results=str(source),
        original_results_sha256=sha(source), raw_sha256=hashes,
        samples_per_side=90, all_public_fingerprints_paired=True,
        all_four_operation_wall_statistics_match=True,
        original_optimized_library_sha256=record["optimized_sha256"],
        source_code_equivalence_not_inferred=True)
    save(H / f"pike{level}-prior-evidence-audit.json", result)
    print("PIKE PRIOR RAW AUDIT PASS", level, len(hashes), flush=True)
