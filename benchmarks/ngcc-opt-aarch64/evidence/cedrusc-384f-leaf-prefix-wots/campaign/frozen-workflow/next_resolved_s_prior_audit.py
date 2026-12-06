"""Bind the observed original ReSolveD small-profile samples to table rows."""
import csv
import json
import math
from pathlib import Path
import statistics
from next_pair import H, R, save, sha

source = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/repo-compat/qualified-all/sign-21/results.json")
data = json.loads(source.read_text())
with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))
for csp in (160, 256):
    parameter = f"ReSolveD-alpha-{csp}s"
    previous = [row for row in rows if
                (row["candidate_id"], row["parameter"]) == ("sign-21", parameter)]
    assert len(previous) == 4
    record = next(row for row in data["results"] if
                  (row["id"], row["parameter"]) == ("sign-21", parameter))
    arrays = {side: {"wall": [], "cpu": [], "cases": {}}
              for side in ("baseline", "optimized")}
    hashes, sizes = {}, {}
    for item in record["records"]:
        side, batch = item["kind"], item["batch"]
        assert side in arrays and batch not in arrays[side]["cases"]
        path = source.parent / item["raw"]
        assert sha(path) == item["sha256"]
        raw = json.loads(path.read_text())
        assert raw["id"] == "sign-21" and raw["instance"] == parameter
        assert raw["validation"] == "pass" and raw["complete"] is True
        assert raw["worker_threads"] == 1 and raw["unit"] == "ns"
        samples = raw["samples"]
        assert isinstance(samples, int) and samples > 0
        cases = raw["public_case_fnv1a64"]
        assert len(cases) == samples
        arrays[side]["cases"][batch] = cases
        sizes[f"{side}-{batch}"] = samples
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            assert len(raw[key]) == samples
            assert all(set(value) == {"keygen", "sign", "verify"} and
                       all(math.isfinite(v) and v > 0 for v in value.values())
                       for value in raw[key])
            arrays[side][clock].extend(raw[key])
        hashes[str(path)] = sha(path)
    assert arrays["baseline"]["cases"] == arrays["optimized"]["cases"]
    for row in previous:
        op = row["operation"]
        sample = [sum(value.values()) if op == "end_to_end" else value[op]
                  for value in arrays["optimized"]["wall"]]
        assert int(row["samples"]) == len(sample)
        assert abs(statistics.mean(sample) / 1000 - float(row["mean_us"])) < 1.1e-6
        assert abs(statistics.median(sample) / 1000 - float(row["median_us"])) < 1.1e-6
    result = dict(status="PASS", parameter=parameter,
        previous_table_rows=previous, original_results=str(source),
        original_results_sha256=sha(source), raw_sha256=hashes,
        observed_samples_by_batch=sizes,
        all_public_fingerprints_paired=True,
        all_four_operation_wall_statistics_match=True,
        original_optimized_library_sha256=record["optimized_sha256"],
        original_kat_receipt=record["kat"],
        source_code_equivalence_not_inferred=True,
        next_trial_timing_required="Three-way reference/current/candidate, three batches of thirty.")
    save(H / f"resolved{csp}s-prior-evidence-audit.json", result)
    print("RESOLVED SMALL PRIOR AUDIT PASS", parameter, sizes, flush=True)
