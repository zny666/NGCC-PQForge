"""Verify every staged path and its exact raw Git blob bytes."""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
review = json.loads((HERE / "tsuov256-publication/publication-review.json").read_bytes())
expected = {"benchmarks/ngcc-opt-aarch64/comparison.csv", "benchmarks/ngcc-opt-aarch64/README.md"}
for name in ("tsuov256",):
    parent = json.loads((HERE / (name + "-parent-review.json")).read_bytes())
    expected.update(parent["patch_outputs_sha256"])
for folder in review["evidence"]:
    root = REPO / "benchmarks/ngcc-opt-aarch64/evidence" / folder
    expected.update(str(p.relative_to(REPO)) for p in root.rglob("*") if p.is_file())
checked = set()
for raw in sys.stdin.buffer.read().split(b"\0"):
    if not raw:
        continue
    meta, rel = raw.split(b"\t", 1)
    path = rel.decode()
    if path not in expected:
        continue
    mode, oid, stage = meta.split()
    assert mode == b"100644" and stage == b"0"
    content = (REPO / path).read_bytes()
    expected_oid = hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()
    assert expected_oid == oid.decode(), path
    checked.add(path)
assert checked == expected, sorted(expected - checked)
report = dict(status="PASS", raw_index_blobs_equal_worktree=True, checked_files=len(checked))
(HERE / "tsuov256-publication/publication-index-verification.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report))
