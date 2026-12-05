"""Read back exact archived origins, manifests, cache hashes and CSV prefix."""
import csv
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

table = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
before, after = (HERE.parent / "breadth-r11/baseline.csv").read_bytes(), table.read_bytes()
receipt = load(HERE / "tsuov256-publication/publication-review.json")
assert sha(table) == receipt["published_table_sha256"]
assert after.startswith(before)
rows = list(csv.DictReader(io.StringIO(after.decode())))
assert len(rows) == len({tuple(r[k] for k in ("candidate_id", "parameter", "backend", "api", "operation")) for r in rows}) == 2086
expected, counts = [], {}
for folder in ("tsuov-256",):
    root = table.parent / "evidence" / folder
    manifest = load(root / "manifest.json")
    actual = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} - {"manifest.json"}
    assert actual == set(manifest), folder
    for rel, digest in manifest.items():
        assert sha(root / rel) == digest, (folder, rel)
    for rel, record in load(root / "artifact-origins.json").items():
        assert sha(root / rel) == sha(Path(record["cache_path"])) == record["sha256"]
    publication = load(root / "publication.json")
    assert publication["source_table_sha256"] == receipt["source_table_sha256"]
    assert publication["published_table_sha256"] == sha(table) and publication["preserved_rows"] == 2082
    for path, digest in publication["cache_only_identities"].items():
        assert sha(Path(path)) == digest
    expected.extend(publication["rows"])
    assert publication["decision"] == "PROMOTE"
    review = load(root / "parent-review.json")
    for rel, digest in review["accepted_overlay_sha256"].items():
        assert sha(REPO / rel) == digest
    assert load(root / "parent/verified.json")["status"] == "PASS"
    counts[folder] = len(actual) + 1
assert rows[-4:] == expected
for rel, digest in load(HERE / "baseline.json")["reference_hashes"].items():
    assert sha(REPO / rel) == digest
report = dict(status="PASS", total_rows=2086, appended_rows=4, changed_existing_rows=0,
    original_prefix_bytes_equal=True, all_archive_bytes_and_origins_equal=True,
    reference_bytes_equal=True, archive_files=counts, table_sha256=sha(table))
(HERE / "tsuov256-publication/publication-final-verification.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report))
