#!/usr/bin/env python3
"""Publish a coverage extension: replace a candidate's CSV rows and refresh its
bilingual evidence tables from a qualify run.

Handles the case where implementation.json already declared parameters that were
never published, so no new kernel is involved - only build + qualify + publish.
The source-recipe table is rebuilt from implementation.json (parameters sharing
one glue set are grouped), and the result table is rebuilt from the run's
result.json so the published numbers cannot drift from the measurement.

Usage: python3 tools/publish_coverage_extension.py <id>=<qualify-run-dir> ...
"""
import csv
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSV = ROOT / "benchmarks/ngcc-opt-rva23/comparison.csv"
EV = ROOT / "benchmarks/ngcc-opt-rva23/evidence"


def declared(cid):
    cfg = json.loads((ROOT / "vendor/ngcc-opt-rva23" / cid / "implementation.json").read_text())
    return set(cfg["parameters"])


def run_rows(run_dir, cid):
    keep = declared(cid)
    out = []
    for f in sorted(pathlib.Path(run_dir).glob(f"{cid}/*/result.json")):
        d = json.loads(f.read_text())
        e = [r for r in d["summary"] if r["operation"] == "end_to_end"][0]
        assert d["kat"]["status"] == "pass", (cid, d["parameter"])
        if d["parameter"] not in keep:
            continue
        out.append((d["parameter"],
                    e["baseline_wall_mean_ns"] / e["optimized_wall_mean_ns"],
                    e["samples"], d["status"]))
    assert out, cid
    return sorted(out)


def replace_csv(cid, run_dir):
    new = subprocess.run([sys.executable, str(ROOT / "tools/publish_rva23_rows.py"),
                          f"{cid}={run_dir}"], capture_output=True, text=True, check=True).stdout
    import io
    keep = declared(cid)
    newrows = [r for r in csv.DictReader(io.StringIO(new)) if r["parameter"] in keep]
    rows = list(csv.DictReader(open(CSV)))
    fields = list(rows[0].keys())
    out, done = [], False
    for r in rows:
        if r["candidate_id"] == cid:
            if not done:
                out += newrows
                done = True
        else:
            out.append(r)
    assert done, cid
    with open(CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
    return len(newrows), len(out)


def glue_groups(cid):
    cfg = json.loads((ROOT / "vendor/ngcc-opt-rva23" / cid / "implementation.json").read_text())
    groups = {}
    for p in cfg["parameters"]:
        entry = cfg.get("overrides", {}).get(p, cfg.get("default", {}))
        key = tuple(sorted(entry.get("replace", {}).values())) + tuple(sorted(entry.get("add", [])))
        groups.setdefault(key, []).append(p)
    return [(sorted(v), k) for k, v in groups.items()]


def source_table(cid, unit):
    hdr = "| 参数 | 接入源码 |" if unit == "×" else "| Parameter | Source recipe |"
    lines = [hdr, "| --- | --- |"]
    for params, files in glue_groups(cid):
        links = "<br>".join(f"[{f}](../../../../vendor/ngcc-opt-rva23/{cid}/{f})" for f in files)
        lines.append("| %s | %s |" % ("<br>".join(params), links or "—"))
    return "\n".join(lines)


def table_end(text, start):
    """End of the markdown table whose header is at character offset start.

    A second table may follow immediately with no blank line, so stop when a
    row is itself the header of a new table (its next line is a separator).
    """
    lines = text.splitlines(keepends=True)
    sep = lambda l: bool(re.fullmatch(r"[\s|:\-]+", l.strip())) and "-" in l
    i = text[:start].count("\n") + 2   # character offset -> line index, skip header+separator
    while i < len(lines) and lines[i].lstrip().startswith("|"):
        if i + 1 < len(lines) and sep(lines[i + 1]):
            break
        i += 1
    return sum(len(l) for l in lines[:i])


def refresh(cid, rows):
    for fn, unit in (("README.md", "×"), ("README-en.md", "x")):
        p = EV / cid / fn
        t = p.read_text()
        hdr = "| 参数 | 端到端均值提升 | N |" if unit == "×" else "| Parameter | End-to-end mean speedup | N |"
        i = t.index(hdr)
        j = table_end(t, i)
        body = hdr + "\n| --- | ---: | ---: |\n" + "".join(
            "| %s | %.2f%s | %d |\n" % (a, v, unit, n) for a, v, n, _ in rows)
        t = t[:i] + body.rstrip("\n") + t[j:]
        shdr = "| 参数 | 接入源码 |" if unit == "×" else "| Parameter | Source recipe |"
        i = t.index(shdr)
        j = table_end(t, i)
        t = t[:i] + source_table(cid, unit) + "\n" + t[j:]
        p.write_text(t)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        cid, run_dir = arg.split("=", 1)
        rows = run_rows(run_dir, cid)
        n, total = replace_csv(cid, run_dir)
        refresh(cid, rows)
        npass = sum(1 for r in rows if r[3] in ("pass", "target"))
        print("%-9s %2d params, %3d CSV rows (total %d), pass/target %d, range %.2f-%.2f"
              % (cid, len(rows), n, total, npass,
                 min(r[1] for r in rows), max(r[1] for r in rows)))
    # CI's publication job byte-compares a regenerated overview, so any CSV
    # change must be followed by this or the check fails.
    subprocess.run([sys.executable, str(ROOT / "tools/generate_benchmark_overview.py")],
                   check=True, capture_output=True, text=True)
    subprocess.run([sys.executable, str(ROOT / "tools/generate_benchmark_overview.py"),
                    "--check"], check=True, capture_output=True, text=True)
    print("overview regenerated and verified")