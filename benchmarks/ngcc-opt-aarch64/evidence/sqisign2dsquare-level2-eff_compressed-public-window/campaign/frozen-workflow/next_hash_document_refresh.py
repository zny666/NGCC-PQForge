"""Refresh fixed-name performance entrypoints from the final released CSV."""
import csv
import fcntl
import json
from pathlib import Path
import re
import sys
from next_pair import H, R, save, sha


def prepare():
    assert (H/"continuous-supervision-wave-01/summary.json").exists()
    assert json.loads((H/"hash-report-integration-preflight.json").read_text())["status"] == "PASS"
    table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    rows = list(csv.DictReader(table.open()))
    assert rows and all(row["candidate_id"] and row["parameter"] for row in rows)
    candidates = len({row["candidate_id"] for row in rows})
    parameters = len({(row["candidate_id"],row["parameter"]) for row in rows})
    count = f"{candidates} 个候选、{parameters} 个参数、{len(rows)} 行"
    paths = ("README.md","benchmarks/README.md","docs/performance-collection.md",
             "benchmarks/ngcc-opt-aarch64/README.md")
    draft = H/"final-document-draft"
    draft.mkdir(exist_ok=True)
    records = {}
    for rel in paths:
        source = R/rel
        original = source.read_text()
        rewritten, changes = re.subn(r"\d+ 个候选、\d+ 个参数、\d+ 行",count,original)
        assert changes == 1,(rel,changes)
        if rel == "benchmarks/ngcc-opt-aarch64/README.md":
            for publication in sorted((source.parent/"evidence").glob("*-direct-blocks/publication.json")):
                record = json.loads(publication.read_text())
                if record["state"] != "RELEASED":
                    continue
                parameter = record["parameter"]
                link = f"evidence/{publication.parent.name}/README.md"
                assert (publication.parent/"README.md").is_file()
                if link not in rewritten:
                    rewritten += f"\n[{parameter} 优化与验证证据]({link})。\n"
        target = draft/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(rewritten)
        records[rel] = dict(original_sha256=sha(source),draft_sha256=sha(target))
    save(draft/"manifest.json",dict(status="PASS",table_sha256=sha(table),
         candidates=candidates,parameters=parameters,operation_rows=len(rows),files=records))
    print("FINAL DOCUMENT DRAFT READY",count,flush=True)


def install():
    draft = H/"final-document-draft"
    record = json.loads((draft/"manifest.json").read_text())
    assert record["status"] == "PASS"
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease,fcntl.LOCK_EX)
        assert sha(R/"benchmarks/ngcc-opt-aarch64/comparison.csv") == record["table_sha256"]
        for rel,values in record["files"].items():
            assert sha(R/rel) == values["original_sha256"]
            assert sha(draft/rel) == values["draft_sha256"]
        for rel in record["files"]:
            (R/rel).write_text((draft/rel).read_text())
    save(H/"final-document-install.json",dict(status="PASS",manifest_sha256=sha(draft/"manifest.json")))
    print("FINAL DOCUMENT COUNTS AND RELEASE LINKS UPDATED",flush=True)


if __name__ == "__main__":
    {"prepare":prepare,"install":install}[sys.argv[1]]()
