"""Preserve a validated, already published VEDAK full-API predecessor."""
from next_pair import R, save, sha
from next_vedak_bytepadding_report import validate
from next_chash_report import recompute
from pathlib import Path
import json
import shutil


def check(root, parameter, rows, current_build=None):
    root = Path(root)
    result = validate(root)
    assert result["status"] == "PASS" and result["parameter"] == parameter
    pub = json.loads((root/"publication.json").read_text())
    stats, hashes, fp, decision = recompute(root/"raw", "hash-27", parameter)
    assert decision == "PROMOTE" and len(hashes) == 9
    assert stats == pub["statistics"]
    assert len(rows) == 2
    for row in rows:
        assert row["candidate_id"] == "hash-27" and row["parameter"] == parameter
        for key, value in stats["wall"]["candidate"][row["operation"]].items():
            assert abs(float(row[key])-value) <= 1.1e-6
    adopted = json.loads((root/"main/build.json").read_text())
    if current_build is not None:
        assert current_build["inputs_sha256"] == adopted["inputs_sha256"]
    return dict(status="PASS", prior_table_rows=rows, raw_sha256=hashes,
                predecessor_manifest_sha256=sha(root/"manifest.json"),
                predecessor_workflow=pub["workflow"], prior_statistics=stats,
                fingerprints=fp, adopted_inputs_sha256=adopted["inputs_sha256"],
                predecessor_validation=result, repetitions=256)


def collect(lane, identity, parameter, rows):
    assert identity == "hash-27"
    lane = Path(lane)
    selected = [r for r in rows if r["candidate_id"] == identity and r["parameter"] == parameter]
    origin = R/"benchmarks/ngcc-opt-aarch64/evidence"/(parameter.lower()+"-bytepadding")
    current = json.loads((lane/"current"/parameter/"build/hash-27.build.json").read_text())
    record = check(origin, parameter, selected, current)
    dest = lane/parameter/"prior-preserved"
    dest.mkdir()
    shutil.copytree(origin, dest/"predecessor")
    copied = check(dest/"predecessor", parameter, selected, current)
    assert copied == record
    record["collector_sha256"] = sha(__file__)
    save(dest/"prior-record.json", record)
    save(dest/"manifest.json", {str(f.relative_to(dest)):sha(f) for f in dest.rglob("*")
                               if f.is_file() and f != dest/"manifest.json"})
    print("VEDAK PUBLISHED PREDECESSOR PRESERVED", parameter, "9 raw records", flush=True)
