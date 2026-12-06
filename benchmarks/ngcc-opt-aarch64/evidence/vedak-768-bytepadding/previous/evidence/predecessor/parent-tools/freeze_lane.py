"""Append source identities and a new parameter to the rolling frozen batch."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
name, identity, parameter = sys.argv[1:]
baseline = json.loads((HERE / "baseline.json").read_text())
head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
assert head == baseline["head"]
for relative in subprocess.check_output(["git", "ls-files", "vendor/ngcc/" + identity,
                                        "vendor/ngcc-opt-aarch64/" + identity], cwd=REPO, text=True).splitlines():
    path = REPO / relative
    if path.is_file():
        value = hashlib.sha256(path.read_bytes()).hexdigest()
        baseline["source_hashes"][relative] = value
        if relative.startswith("vendor/ngcc/"):
            baseline["reference_hashes"][relative] = value
assert [identity, parameter] not in baseline["targets"]
baseline["targets"].append([identity, parameter])
baseline["assignments"] += 1
(HERE / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
assignment = {
    "name": name, "candidate_id": identity, "parameter": parameter,
    "lane": str(Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume") / (name + "-breadth-r07")),
    "baseline_head": head,
}
(HERE / (name + "-assignment.json")).write_text(json.dumps(assignment, indent=2) + "\n")
print(json.dumps(assignment))
