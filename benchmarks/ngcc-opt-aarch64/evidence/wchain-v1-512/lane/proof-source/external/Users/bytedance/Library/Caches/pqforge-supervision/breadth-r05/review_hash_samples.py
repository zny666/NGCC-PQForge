"""Parent review of short complete hash calls with retained native batch timings."""
import json
import math
from pathlib import Path
from review_samples import sha, stats


def review(identity, parameter, paths, repetitions):
    assert type(repetitions) is int and 1 <= repetitions <= 4096
    values, raw, hashes = {}, {}, {}
    for side, backend in (("installed", "Reference_Implementation"),
                          ("candidate", "AArch64_Assembly")):
        assert len(paths[side]) == 3
        values[side] = {"wall": [], "cpu": []}
        for batch, filename in enumerate(paths[side]):
            path = Path(filename)
            data = json.loads(path.read_text())
            assert data["schema"] == 1 and data["id"] == identity
            assert data["instance"] == parameter and data["actual_backend"] == backend
            assert data["validation"] == "pass" and data["complete"] is True
            assert data["unit"] == "ns" and data["samples"] == 30
            assert data["worker_threads"] == 1 and data["message_bytes"] == 56
            assert data["scope"] == "pqforge-reference-api"
            assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert data["hash_repetitions"] == repetitions
            assert len(data["public_case_fnv1a64"]) == 30
            for clock, key, elapsed_key in (
                ("wall", "measurements", "hash_batch_elapsed_ns"),
                ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                samples = data[key]
                assert len(samples) == 30
                elapsed = data[elapsed_key] if repetitions > 1 else None
                if elapsed is not None:
                    assert len(elapsed) == 30
                for index, sample in enumerate(samples):
                    assert set(sample) == {"hash"}
                    duration = sample["hash"]
                    assert type(duration) in (int, float) and math.isfinite(duration) and duration > 0
                    if elapsed is not None:
                        assert type(elapsed[index]) is int and elapsed[index] > 0
                        assert math.isclose(duration, elapsed[index] / repetitions,
                                            rel_tol=1e-10, abs_tol=1e-8)
                    values[side][clock].append(duration)
            raw[side, batch] = data
            hashes[str(path)] = sha(path)
    for batch in range(3):
        assert raw["installed", batch]["public_case_fnv1a64"] == raw["candidate", batch]["public_case_fnv1a64"]
    statistics = {}
    for clock in ("wall", "cpu"):
        statistics[clock] = {}
        for side in values:
            summary = stats(values[side][clock])
            statistics[clock][side] = {"hash": summary, "end_to_end": dict(summary)}
        statistics[clock]["e2e_reduction_percent"] = {
            name: 100 * (1 - statistics[clock]["candidate"]["hash"][name + "_us"] /
                         statistics[clock]["installed"]["hash"][name + "_us"])
            for name in ("mean", "median")}
    accepted = all(v >= 1 for v in statistics["wall"]["e2e_reduction_percent"].values())
    accepted = accepted and all(v > 0 for v in statistics["cpu"]["e2e_reduction_percent"].values())
    return {"candidate_id": identity, "parameter": parameter, "raw_sha256": hashes,
            "all_public_checksums_equal": True, "hash_repetitions": repetitions,
            "actual_samples_per_side": 90, "statistics": statistics,
            "parent_timing_gate": "PASS" if accepted else "HOLD",
            "scope": "Complete hash API; raw native batch elapsed times retain repetition binding.",
            "p95_method": "Linear interpolation at 0.95*(n-1); sample standard deviation."}
