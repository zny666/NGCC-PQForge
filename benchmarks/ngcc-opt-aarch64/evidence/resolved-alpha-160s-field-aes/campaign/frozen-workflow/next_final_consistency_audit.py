"""Read-only final consistency check; invoke only after report owner exits."""
import csv
import hashlib
import json
from pathlib import Path
import re

H = Path(__file__).resolve().parent
R = Path("/Users/bytedance/dev/PQForge")
OUT = R.parent / "deliverables/pqforge-acceleration"
DOCS = ("README.md", "benchmarks/README.md", "docs/performance-collection.md",
        "benchmarks/ngcc-opt-aarch64/README.md")
FIELDS = ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us")


def load(path):
    return json.loads(path.read_text())


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def audit():
    owner = load(H / "final-report-exit-continuation/summary.json")
    assert owner["status"] == "PASS", "Report owner must finish successfully first"
    summary = load(OUT / "audit.json")
    assert summary == owner["audit"]
    assert summary["errors"] == summary["unpaired"] == []
    assert summary["candidates"] == 119 and summary["parameters"] == 589
    assert summary["paired_parameters"] == summary["optimized_parameters"]
    table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
    table_digest = hashlib.sha256(table.read_bytes()).hexdigest()
    rows = read_csv(table)
    keys = [(row["candidate_id"], row["parameter"], row["operation"]) for row in rows]
    assert len(keys) == len(set(keys)), "Duplicate operation rows"
    candidates = len({row["candidate_id"] for row in rows})
    parameters = len({(row["candidate_id"], row["parameter"]) for row in rows})
    assert candidates == summary["optimized_candidates"]
    assert parameters == summary["optimized_parameters"]
    expected_count = f"{candidates} 个候选、{parameters} 个参数、{len(rows)} 行"
    draft = owner["documents"]
    assert draft["table_sha256"] == table_digest
    assert draft["operation_rows"] == len(rows)
    for rel in DOCS:
        text = (R / rel).read_text()
        assert re.findall(r"\d+ 个候选、\d+ 个参数、\d+ 行", text) == [expected_count], rel
        digest = hashlib.sha256((R / rel).read_bytes()).hexdigest()
        assert digest == draft["files"][rel]["draft_sha256"], rel
    report_rows = read_csv(OUT / "parameters.csv")
    algorithm_rows = read_csv(OUT / "algorithms.csv")
    assert len(report_rows) == 589 and len(algorithm_rows) == 119
    report_by_key = {(row["candidate_id"], row["parameter"]): row for row in report_rows}
    assert len(report_by_key) == len(report_rows)
    progress = (OUT / "PROGRESS.md").read_text()
    entry = (R / DOCS[-1]).read_text()
    released = []
    for path in sorted((R / "benchmarks/ngcc-opt-aarch64/evidence").glob(
            "*-direct-blocks/publication.json")):
        publication = load(path)
        if publication["state"] != "RELEASED":
            continue
        parameter = publication["parameter"]
        key = publication["candidate_id"], parameter
        selected = [row for row in rows if (row["candidate_id"], row["parameter"]) == key]
        assert len(selected) == 2 and selected == publication["rows"], parameter
        stats = publication["statistics"]["wall"]["candidate"]["end_to_end"]
        for row in selected:
            assert row["samples"] == "90"
            assert all(row[field] == f"{stats[field]:.6f}" for field in FIELDS), parameter
        report = report_by_key[key]
        assert report["evidence_source"] == str(path), parameter
        for metric in ("mean", "median"):
            assert abs(float(report["current_" + metric + "_us"]) - stats[metric + "_us"]) < 1.1e-6
        assert f"| {parameter} |" in progress, parameter
        link = f"evidence/{path.parent.name}/README.md"
        assert f"]({link})" in entry and (path.parent / "README.md").is_file(), parameter
        released.append(parameter)
    assert {"LLH-512", "LLH-768", "LLH-1024",
            *("Eijen-" + str(width) for width in (256, 384, 512, 768, 1024))} <= set(released)
    assert summary["audits"]["hash_direct_release_packages"] == len(released)
    print(json.dumps(dict(status="PASS", read_only=True, optimized_candidates=candidates,
          optimized_parameters=parameters, operation_rows=len(rows),
          report_candidates=119, report_parameters=589,
          released_hash_parameters=released, final_table_sha256=table_digest),
          ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    audit()
