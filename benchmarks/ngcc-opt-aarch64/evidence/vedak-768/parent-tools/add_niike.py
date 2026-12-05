"""Freeze the next independent NIIKE lane."""
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
baseline = json.loads((HERE / "baseline.json").read_text())
head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
assert head == baseline["head"]
paths = subprocess.check_output(["git", "ls-files", "vendor/ngcc/kex-08"], cwd=REPO, text=True).splitlines()
for relative in paths:
    path = REPO / relative
    if path.is_file():
        value = hashlib.sha256(path.read_bytes()).hexdigest()
        baseline["source_hashes"][relative] = value
        baseline["reference_hashes"][relative] = value
baseline["targets"].append(["kex-08", "NIIKE-lv128"])
baseline["assignments"] = 3
(HERE / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
assignment = {
    "name": "niike128", "candidate_id": "kex-08", "parameter": "NIIKE-lv128",
    "lane": "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/niike128-breadth-r07",
    "baseline_head": head,
}
(HERE / "niike128-assignment.json").write_text(json.dumps(assignment, indent=2) + "\n")
agents = json.loads((HERE / "agents.json").read_text())
qctm = json.loads((HERE / "qctm128-assignment.json").read_text())
qctm["id"] = "arun_6b13f2776c2866494c4928b5"
assert not any(e["name"] == "qctm128" for e in agents["agents"])
agents["agents"].append(qctm)
(HERE / "agents.json").write_text(json.dumps(agents, indent=2) + "\n")
print(json.dumps(assignment))
