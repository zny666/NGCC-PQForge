"""Freeze clean current publication for rolling Thunder768 and later breadth lanes."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
NEXT = HERE.parent / "breadth-r08"
REPO = Path("/Users/bytedance/dev/PQForge")
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO, text=True).strip()
table = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
assert hashlib.sha256(table.read_bytes()).hexdigest() == "c17d2b09ca662d60cc1bfd149936a66eae7810e53e0a8f1f4c7e38f4ad3eb9c4"
baseline = json.loads((HERE / "baseline.json").read_text())
for rel, expected in baseline["reference_hashes"].items():
    assert hashlib.sha256((REPO / rel).read_bytes()).hexdigest() == expected
rows = list(csv.DictReader(table.open()))
assert len(rows) == 2070
covered = {(r["candidate_id"], r["parameter"]) for r in rows}
statuses = json.loads((REPO / "benchmarks/data/aarch64/performance.json").read_text())["statuses"]
selected = []
for name, candidate, parameter in (("thunder768", "hash-33", "Thunder-768"),
    ("bit256", "sign-02", "BiT-256"), ("tsuov256", "sign-31", "TSUOV_256"),
    ("yuanyang1024", "kem-40", "yuanyang-1024")):
    assert (candidate, parameter) not in covered
    entries = [s for s in statuses if s.get("id") == candidate and s.get("module") == f"{candidate}/lib/lib{parameter}.so"]
    assert len(entries) == 1 and entries[0]["status"] == "pass"
    selected.append(dict(name=name, candidate_id=candidate, parameter=parameter,
        reference_metadata_instance=entries[0]["instance"], baseline_head=head,
        lane=str(BASE / (name + "-breadth-r08")), state="queued"))
baseline.update(head=head, table_sha256=hashlib.sha256(table.read_bytes()).hexdigest(), assignments=4)
for path in (REPO / "vendor/ngcc-opt-aarch64").rglob("*"):
    if path.is_file():
        baseline["source_hashes"][str(path.relative_to(REPO))] = hashlib.sha256(path.read_bytes()).hexdigest()
NEXT.mkdir(exist_ok=True)
assert not (NEXT / "baseline.json").exists()
(NEXT / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
(NEXT / "baseline.csv").write_bytes(table.read_bytes())
(NEXT / "assignments.json").write_text(json.dumps(dict(baseline_head=head,
    native_limit=4, assignments=selected), indent=2) + "\n")
print(json.dumps(dict(status="PASS", head=head, queued=selected), indent=2))
