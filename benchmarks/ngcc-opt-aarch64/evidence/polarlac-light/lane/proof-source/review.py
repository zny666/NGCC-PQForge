import json
import math
import statistics
from lane import L, save, sha

ops = ("keygen", "encaps", "decaps")
data = {s: [json.loads((L / f"formal-{s}-{b}.json").read_text()) for b in range(3)]
        for s in ("installed", "candidate")}
for side, batches in data.items():
    for d in batches:
        assert d["id"] == "kem-30" and d["instance"] == "POLARLAC-Light"
        assert d["complete"] and d["validation"] == "pass" and d["samples"] == 30
        assert d["unit"] == "ns" and d["worker_threads"] == 1 and d["message_bytes"] == 56
        assert d["seed_schedule"] == "original-48-byte-sample-index-v1"
        assert d["actual_backend"] == ("Reference_Implementation" if side == "installed" else "AArch64_Assembly")
        for key in ("measurements", "cpu_measurements"):
            assert len(d[key]) == 30
            assert all(set(row) == set(ops) and all(math.isfinite(x) and x > 0 for x in row.values()) for row in d[key])
for b in range(3):
    assert data["installed"][b]["public_case_fnv1a64"] == data["candidate"][b]["public_case_fnv1a64"]
summary = {}
for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
    summary[clock] = {}
    for side, batches in data.items():
        rows = [r for d in batches for r in d[key]]
        summary[clock][side] = {}
        for op in (*ops, "end_to_end"):
            values = [sum(r.values()) if op == "end_to_end" else r[op] for r in rows]
            summary[clock][side][op] = {"samples": 90, "mean_us": statistics.mean(values) / 1000,
                "median_us": statistics.median(values) / 1000, "stdev_us": statistics.stdev(values) / 1000}
    summary[clock]["e2e_reduction_percent"] = {stat: 100 * (1 -
        summary[clock]["candidate"]["end_to_end"][stat + "_us"] /
        summary[clock]["installed"]["end_to_end"][stat + "_us"]) for stat in ("mean", "median")}
passed = all(x >= 1 for x in summary["wall"]["e2e_reduction_percent"].values()) and all(
    x > 0 for x in summary["cpu"]["e2e_reduction_percent"].values())
save(L / "timing-review.json", {"statistics": summary, "decision": "PROMOTE" if passed else "HOLD",
    "public_checksums_equal": True, "raw_sha256": {f"formal-{s}-{b}.json": sha(L / f"formal-{s}-{b}.json")
                                              for s in data for b in range(3)}})
print((L / "timing-review.json").read_text())
