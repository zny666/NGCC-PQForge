"""Freeze current clean publication for the next single uncovered signature lane."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
NEXT = HERE.parent / "breadth-r07"
REPO = Path("/Users/bytedance/dev/PQForge")
head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
assert head == "4f156b94f28e084ef9743221d6cebae42c5f70f2"
assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO, text=True).strip()
baseline = json.loads((HERE / "baseline.json").read_text())
for relative, expected in baseline["reference_hashes"].items():
    assert hashlib.sha256((REPO / relative).read_bytes()).hexdigest() == expected
table = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
rows = list(csv.DictReader(table.open()))
parameter = "sm4th_em_d2_128f_loose"
assert not any(row["candidate_id"] == "sign-05" and row["parameter"] == parameter for row in rows)
statuses = json.loads((REPO / "benchmarks/data/aarch64/performance.json").read_text())["statuses"]
assert any(row["id"] == "sign-05" and row["module"] == f"sign-05/lib/lib{parameter}.so" and row["status"] == "pass" for row in statuses)
baseline.update(head=head, table_sha256=hashlib.sha256(table.read_bytes()).hexdigest(),
                assignments=1)
for directory in ("hash-30", "hash-32"):
    for path in (REPO / "vendor/ngcc-opt-aarch64" / directory).rglob("*"):
        if path.is_file():
            baseline["source_hashes"][str(path.relative_to(REPO))] = hashlib.sha256(path.read_bytes()).hexdigest()
NEXT.mkdir(exist_ok=True)
(NEXT / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
(NEXT / "baseline.csv").write_bytes(table.read_bytes())
(NEXT / "assignment.json").write_text(json.dumps(dict(name="chinith128f", candidate_id="sign-05",
    parameter=parameter, lane="/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/chinith128f-breadth-r07",
    baseline_head=head), indent=2) + "\n")
print(json.dumps(dict(status="PASS", head=head, parameter=parameter, preserved_rows=len(rows))))
