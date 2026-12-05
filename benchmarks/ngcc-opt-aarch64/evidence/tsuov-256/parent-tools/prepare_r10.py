"""Freeze published Git objects while an unrelated parent build runs."""
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
NEXT = HERE.parent / "breadth-r10"
REPO = Path("/Users/bytedance/dev/PQForge")
HEAD = "95a071083177ccf19fc1c9a5131566254bae957f"
def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO)
def sha(data):
    return hashlib.sha256(data).hexdigest()
assert git("rev-parse", "origin/main").decode().strip() == HEAD
table = git("show", HEAD + ":benchmarks/ngcc-opt-aarch64/comparison.csv")
assert sha(table) == "607df1a8666b5546f748c3b0e03ec1b2f96c5d4f535abb5860a645276b4ca222"
rows = list(csv.DictReader(io.StringIO(table.decode())))
assert len(rows) == 2078
assert not any(r["candidate_id"] == "hash-33" and r["parameter"] == "Thunder-1024" for r in rows)
baseline = json.loads((HERE / "baseline.json").read_bytes())
archive = tarfile.open(fileobj=io.BytesIO(git("archive", HEAD, "vendor/ngcc-opt-aarch64")))
for item in archive:
    if item.isfile():
        baseline["source_hashes"][item.name] = sha(archive.extractfile(item).read())
statuses = json.loads(git("show", HEAD + ":benchmarks/data/aarch64/performance.json"))["statuses"]
entry = [s for s in statuses if s.get("id") == "hash-33" and
    s.get("module") == "hash-33/lib/libThunder-1024.so"]
assert len(entry) == 1 and entry[0]["status"] == "pass"
baseline.update(head=HEAD, table_sha256=sha(table), assignments=1)
assignment = dict(name="thunder1024", candidate_id="hash-33", parameter="Thunder-1024",
    reference_metadata_instance=entry[0]["instance"], baseline_head=HEAD,
    lane="/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/thunder1024-breadth-r10",
    state="queued")
assert not (NEXT / "baseline.json").exists()
(NEXT / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
(NEXT / "baseline.csv").write_bytes(table)
(NEXT / "assignments.json").write_text(json.dumps(dict(baseline_head=HEAD,
    native_limit=4, assignments=[assignment]), indent=2) + "\n")
print(json.dumps(dict(status="PASS", head=HEAD, rows=2078, assignment=assignment)))
