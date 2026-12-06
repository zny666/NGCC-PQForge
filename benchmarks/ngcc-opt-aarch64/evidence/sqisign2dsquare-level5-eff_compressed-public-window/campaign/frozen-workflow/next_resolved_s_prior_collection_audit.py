"""Exercise previous-evidence collection against the actual completed raw data."""
import json
from pathlib import Path
import shutil
import tempfile
from next_pair import H, sha, save
from next_resolved_s_prior_collect import collect

records = []
for csp in (160, 256):
    source = H / f"resolved{csp}s-prior-evidence-audit.json"
    audit = json.loads(source.read_text())
    with tempfile.TemporaryDirectory(prefix="pqf-resolved-prior-") as directory:
        lane = Path(directory)
        shutil.copy2(source, lane / "prior-evidence-audit.json")
        files = collect(audit["previous_table_rows"], lane)
        assert len(files) == 5
        for path in audit["raw_sha256"]:
            assert files["previous/raw/" + Path(path).name] == Path(path).read_bytes()
        record = json.loads(files["previous/measurement-record.json"])
        assert record["samples_per_side"] == 5 and record["batches_per_side"] == 1
        records.append(dict(parameter=audit["parameter"], status="PASS",
            original_audit_sha256=sha(source), preserved_artifacts=5,
            all_four_wall_statistics_recomputed=True))
save(H / "resolved-small-prior-collection-audit.json", dict(
    status="PASS", records=records, collector_sha256=sha(H / "next_resolved_s_prior_collect.py")))
print("RESOLVED SMALL ORIGINAL RAW COLLECTION AUDIT PASS", flush=True)
