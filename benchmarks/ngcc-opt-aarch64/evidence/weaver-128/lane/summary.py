import json
from pathlib import Path
import statistics
import sys

lane = Path(__file__).resolve().parent
kind = sys.argv[1]
count = 1 if kind == "smoke" else 3
ops = ("keygen", "encaps", "decaps")
rows = {}
for side in ("installed", "candidate"):
    wall, cpu = [], []
    for batch in range(count):
        data = json.loads((lane/f"{kind}-{side}-{batch}.json").read_text())
        assert data["complete"] and data["validation"] == "pass"
        assert data["samples"] == (5 if kind == "smoke" else 30)
        assert data["message_bytes"] == 56 and data["worker_threads"] == 1
        assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
        assert len(data["measurements"]) == len(data["cpu_measurements"]) == data["samples"]
        wall += data["measurements"]
        cpu += data["cpu_measurements"]
    rows[side] = {}
    for op in (*ops, "e2e"):
        w = [sum(r[o] for o in ops) if op == "e2e" else r[op] for r in wall]
        c = [sum(r[o] for o in ops) if op == "e2e" else r[op] for r in cpu]
        rows[side][op] = {"samples": len(w), "wall_mean_ns": statistics.mean(w),
            "wall_median_ns": statistics.median(w), "cpu_mean_ns": statistics.mean(c),
            "cpu_median_ns": statistics.median(c)}
for batch in range(count):
    a = json.loads((lane/f"{kind}-installed-{batch}.json").read_text())
    b = json.loads((lane/f"{kind}-candidate-{batch}.json").read_text())
    assert a["public_case_fnv1a64"] == b["public_case_fnv1a64"]
gains = {}
for op in (*ops, "e2e"):
    gains[op] = {key.replace("_ns", "_reduction_pct"): 100 * (1 - rows["candidate"][op][key] / rows["installed"][op][key])
        for key in ("wall_mean_ns", "wall_median_ns", "cpu_mean_ns", "cpu_median_ns")}
out = {"statistics": rows, "gains": gains}
(lane/(kind+"-summary.json")).write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
