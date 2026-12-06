"""Read-only dry archive of completed original SQISquare data and source receipts."""
import json
from pathlib import Path
import tempfile
from next_pair import H, budget, save, sha
from next_sqisquare_release import archive_prior
from publish import Archive, digest

audit_path = H / "sqisquare-prior-evidence-audit.json"
audit = json.loads(audit_path.read_text())
assert audit["status"] == "PASS" and len(audit["records"]) == 16
output = H / "sqisquare-prior-preservation-preflight.json"
assert not output.exists()
records = []
with budget.slot():
    with tempfile.TemporaryDirectory(prefix="sqisquare-prior-dry-archive-") as temporary:
        lane = Path(temporary)
        (lane / "prior-evidence-audit.json").write_bytes(audit_path.read_bytes())
        for record in audit["records"]:
            parameter = record["parameter"]
            save(lane / "previous-table-rows.json", record["previous_table_rows"])
            archive = Archive()
            previous = archive_prior(archive, parameter, lane)
            assert len(previous) == 4
            raws = {rel: digest(data) for rel, data in archive.files.items()
                    if rel.startswith("previous/raw/")}
            assert len(raws) == 6
            assert set(raws.values()) == set(record["raw_sha256"].values())
            sources = {rel: digest(data) for rel, data in archive.files.items()
                       if "/source/" in rel}
            assert sources
            assert any(rel.endswith("/implementation.json") for rel in sources)
            records.append(dict(parameter=parameter, archive_files=len(archive.files),
                source_files=len(sources), raw_sha256=raws,
                source_receipts_sha256={rel: digest(data) for rel, data in archive.files.items()
                    if rel.startswith("previous/build-") or rel in (
                        "previous/original_plan.json", "previous/original_results.json",
                        "previous/baseline-manifest.json")},
                current_library_sha256=record["libraries"]["optimized"]["sha256"]))
save(output, dict(status="PASS", parameters=16, prior_raw_records=96,
    prior_evidence_audit_sha256=sha(audit_path), records=records,
    archive_helper_sha256=sha(H / "next_sqisquare_release.py"),
    coordinator_sha256=sha(__file__),
    scope="Read-only original source receipt and exact dry archive; no trial or gain claim."))
print("SQISQUARE PRIOR PRESERVATION PREFLIGHT PASS", len(records), 96, flush=True)
