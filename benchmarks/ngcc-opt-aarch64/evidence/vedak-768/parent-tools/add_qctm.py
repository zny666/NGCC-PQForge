"""Freeze an uncovered parameter before launching its isolated lane."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
baseline = json.loads((HERE / "baseline.json").read_text())
head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
assert head == baseline["head"]
assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO, text=True)
paths = subprocess.check_output(["git", "ls-files", "vendor/ngcc/kem-32"], cwd=REPO, text=True).splitlines()
for relative in paths:
    path = REPO / relative
    if path.is_file():
        value = hashlib.sha256(path.read_bytes()).hexdigest()
        baseline["source_hashes"][relative] = value
        baseline["reference_hashes"][relative] = value
baseline["targets"].append(["kem-32", "QCTM128"])
baseline["assignments"] = 2
(HERE / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
assignment = {
    "name": "qctm128", "candidate_id": "kem-32", "parameter": "QCTM128",
    "lane": "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/qctm128-breadth-r07",
    "baseline_head": head,
}
(HERE / "qctm128-assignment.json").write_text(json.dumps(assignment, indent=2) + "\n")
print(json.dumps(assignment))
