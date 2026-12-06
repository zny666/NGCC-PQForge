"""Parent recomputation of complete KEM API samples, preserving every value."""
import hashlib
import json
import math
from pathlib import Path
import statistics

OPS = ("keygen", "encaps", "decaps")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stats(values):
    ordered = sorted(values)
    position = .95 * (len(values) - 1)
    lower, upper = math.floor(position), math.ceil(position)
    return {"samples": len(values), "mean_us": statistics.mean(values) / 1000,
            "median_us": statistics.median(values) / 1000,
            "p95_us": (ordered[lower] + (ordered[upper] - ordered[lower])
                       * (position - lower)) / 1000,
            "stdev_us": statistics.stdev(values) / 1000,
            "min_us": min(values) / 1000, "max_us": max(values) / 1000}


def review(identity, parameter, files):
    raw, hashes, samples = {}, {}, {}
    for side in ("installed", "candidate"):
        assert len(files[side]) == 3
        samples[side] = {"wall": [], "cpu": []}
        for batch, filename in enumerate(files[side]):
            path = Path(filename)
            data = json.loads(path.read_text())
            assert data["id"] == identity and data["instance"] == parameter
            assert data["validation"] == "pass" and data["complete"] is True
            assert data["samples"] == 30 and data["unit"] == "ns"
            assert data["worker_threads"] == 1 and data["message_bytes"] == 56
            assert data["actual_backend"] == "AArch64_Assembly"
            assert data["scope"] == "pqforge-reference-api"
            assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert len(data["public_case_fnv1a64"]) == 30
            for key, destination in (("measurements", "wall"), ("cpu_measurements", "cpu")):
                values = data[key]
                assert len(values) == 30
                for sample in values:
                    assert set(sample) == set(OPS)
                    assert all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in sample.values())
                samples[side][destination].extend(values)
            raw[side, batch] = data
            hashes[str(path)] = sha(path)
    for batch in range(3):
        assert raw["installed", batch]["public_case_fnv1a64"] == raw["candidate", batch]["public_case_fnv1a64"]
    summary = {}
    for clock in ("wall", "cpu"):
        summary[clock] = {}
        for side in samples:
            summary[clock][side] = {
                operation: stats([sum(sample[op] for op in OPS) if operation == "end_to_end"
                                  else sample[operation] for sample in samples[side][clock]])
                for operation in (*OPS, "end_to_end")}
        summary[clock]["e2e_reduction_percent"] = {
            name: 100 * (1 - summary[clock]["candidate"]["end_to_end"][name + "_us"]
                         / summary[clock]["installed"]["end_to_end"][name + "_us"])
            for name in ("mean", "median")}
    decision = all(v >= 1 for v in summary["wall"]["e2e_reduction_percent"].values())
    decision = decision and all(v > 0 for v in summary["cpu"]["e2e_reduction_percent"].values())
    return {"candidate_id": identity, "parameter": parameter,
            "all_public_checksums_equal": True, "raw_sha256": hashes,
            "statistics": summary, "parent_timing_gate": "PASS" if decision else "HOLD",
            "p95_method": "linear interpolation at 0.95*(n-1); sample standard deviation"}
