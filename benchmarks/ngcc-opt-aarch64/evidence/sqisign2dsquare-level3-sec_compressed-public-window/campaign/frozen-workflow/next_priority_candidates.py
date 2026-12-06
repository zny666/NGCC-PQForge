"""Rank completed paired results for the next independent optimization family."""
import csv
import json
from pathlib import Path
from next_pair import R, H

root = R.parent / "deliverables/pqforge-acceleration"
audit = json.loads((root / "audit.json").read_text())
assert audit["errors"] == [] and audit["unpaired"] == []
with (root / "parameters.csv").open(encoding="utf-8-sig",newline="") as stream:
    rows = list(csv.DictReader(stream))
excluded = {"sign-03", "sign-04", "sign-19"}
ranked = []
for row in rows:
    if row["candidate_id"] in excluded or not row["mean_speedup"] or not row["median_speedup"]:
        continue
    mean = float(row["current_mean_us"])
    if mean < 1000:
        continue
    gain = min(float(row["mean_speedup"]),float(row["median_speedup"]))
    if gain >= 2:
        continue
    ranked.append(dict(candidate_id=row["candidate_id"],parameter=row["parameter"],
        mean_us=mean,median_us=float(row["current_median_us"]),
        mean_speedup=float(row["mean_speedup"]),median_speedup=float(row["median_speedup"]),
        scope=row["comparison_scope"],evidence_source=row["evidence_source"]))
ranked.sort(key=lambda row:(min(row["mean_speedup"],row["median_speedup"]),-row["mean_us"]))
print(json.dumps(dict(verified_snapshot=audit["paired_parameters"],
    excluded_active_families=sorted(excluded),candidates=ranked[:20]),indent=2,ensure_ascii=False),flush=True)
