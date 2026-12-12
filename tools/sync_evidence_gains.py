#!/usr/bin/env python3
"""Give every evidence page one canonical, CSV-generated end-to-end results table.

Caliber is uniform across targets: the gain is the exact ratio of the sums of
per-operation means, optimized over the same platform's *unoptimized reference*
baseline. The synthesized end_to_end row is excluded from the sums because it
duplicates them.

Pages that already carry the canonical table get their rows regenerated in place.
Pages that do not get a canonical section inserted after the title/link block.
Pre-existing tables that report an *incremental* gain over a previously adopted
implementation are kept, but their headers are relabelled so they cannot be read
as reference-baseline numbers.

Usage: tools/sync_evidence_gains.py [--dry-run] [--repo PATH]
"""
import argparse
import collections
import csv
import pathlib
import re
import statistics

TARGETS = (("aarch64", "ngcc-opt-aarch64"), ("rva23", "ngcc-opt-rva23"))
CANON_EN = "| Parameter | End-to-end mean speedup | N |"
CANON_ZH = "| 参数 | 端到端均值提升 | N |"
SEP = "| --- | ---: | ---: |"
E2E = re.compile(r"end[- ]to[- ]end|\be2e\b|端到端", re.I)
MEDIAN = re.compile(r"median|中位数", re.I)
MAX_ROWS = 20

# Optimized-side parameter names that differ from the reference profile's name for
# the same parameter set. Kept explicit so the pairing is auditable rather than
# fuzzy; these are the sets the gain distribution reports as having no same-name
# counterpart.
ALIASES = {
    ("kem-05", "BIKE_v2_128"): "BIKE_128",
    ("kem-05", "BIKE_v2_256"): "BIKE_256",
    ("kem-05", "BIKE_v2_512"): "BIKE_512",
    ("hash-34", "WChain-V1-512"): "WChain-512",
    ("hash-34", "WChain-V2-1024"): "WChain-1024",
}


def operation_sums(path):
    d = collections.defaultdict(float)
    n = {}
    for r in csv.DictReader(path.open()):
        key = (r["candidate_id"], r["parameter"])
        if r["operation"] == "end_to_end":
            n[key] = int(r["samples"])
            continue
        if r["mean_us"]:
            d[key] += float(r["mean_us"])
            n.setdefault(key, int(r["samples"]))
    return d, n


def gains(repo, optdir, reftarget):
    ref, _ = operation_sums(repo / "benchmarks/ngcc" / reftarget / "comparison.csv")
    opt, n = operation_sums(repo / "benchmarks" / optdir / "comparison.csv")
    out = collections.defaultdict(list)
    for key, v in opt.items():
        rk = (key[0], ALIASES.get(key, key[1]))
        if rk in ref and v > 0 and ref[rk] > 0:
            out[key[0]].append((key[1], ref[rk] / v, n.get(key, 0)))
    for cid in out:
        out[cid].sort(key=lambda r: r[0])
    return out


def table(rows):
    body = [f"| {p} | {g:.2f}x | {n} |" for p, g, n in rows]
    return "\n".join([CANON_EN, SEP] + body)


def table_zh(rows):
    body = [f"| {p} | {g:.2f}x | {n} |" for p, g, n in rows]
    return "\n".join([CANON_ZH, SEP] + body)


def section(rows, zh):
    if len(rows) > MAX_ROWS:
        gs = [g for _, g, _ in rows]
        if zh:
            return ("## 端到端结果\n\n"
                    f"该候选有 {len(rows)} 个参数集，超过 Markdown 大表限制，逐参数数值见"
                    "[最终 CSV](../../comparison.csv)。口径：相对同平台无优化参考基线，"
                    "分量均值之和的精确比值。\n\n"
                    f"均值提升中位数 {statistics.median(gs):.2f}x，范围 {min(gs):.2f}x--{max(gs):.2f}x。\n")
        return ("## End-to-end results\n\n"
                f"This candidate has {len(rows)} parameter sets, above the Markdown large-table "
                "limit; per-parameter values are in the [final CSV](../../comparison.csv). "
                "Caliber: exact ratio of the sums of per-operation means against the same "
                "platform's unoptimized reference baseline.\n\n"
                f"Median mean gain {statistics.median(gs):.2f}x, range {min(gs):.2f}x--{max(gs):.2f}x.\n")
    if zh:
        return ("## 端到端结果\n\n"
                "[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。\n\n"
                "逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值"
                "（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。\n\n"
                + table_zh(rows) + "\n")
    return ("## End-to-end results\n\n"
            "The [final CSV](../../comparison.csv) holds per-operation timings and sample counts "
            "for the adopted implementation; CSV times are µs.\n\n"
            "Per-parameter end-to-end mean gain against the same platform's **unoptimized reference "
            "baseline**, as the exact ratio of the sums of per-operation means (per-operation "
            "medians, P95 and other statistics are in the [CSV](../../comparison.csv)). "
            "N is the optimized-side sample count.\n\n" + table(rows) + "\n")


def is_table_header(lines, i):
    return (lines[i].lstrip().startswith("|") and i + 1 < len(lines)
            and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]))


def table_end(lines, i):
    j = i + 2
    while j < len(lines) and lines[j].lstrip().startswith("|"):
        j += 1
    return j


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def roles(head):
    out = []
    for h in head:
        low = h.lower()
        if re.search(r"reduction|下降|降低", low):
            out.append("reduction")
        elif re.search(r"median|中位数", low):
            out.append("median")
        elif re.search(r"\bcpu\b", low):
            out.append("cpu")
        elif re.search(r"parameter|参数", low):
            out.append("param")
        elif re.search(r"end[- ]to[- ]end|\be2e\b|端到端", low):
            out.append("e2e")
        elif re.fullmatch(r"n|samples per side.*|每侧样本数|样本数", low):
            out.append("n")
        else:
            out.append("keep")
    return out


def match_param(cell, known):
    c = re.sub(r"<br>.*", "", cell).strip().strip("`*")
    if c in known:
        return c
    hits = [p for p in known if p and p in cell]
    return hits[0] if len(hits) == 1 else None


def insert_point(lines):
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("#") or not s or (s.startswith("[") and "](" in s):
            i += 1
        else:
            break
    return i


def process(path, rows, dry):
    zh = path.name == "README.md"
    text = path.read_text()
    lines = text.splitlines()
    lookup = {p: (g, n) for p, g, n in rows}
    out = []
    i = 0
    updated = relabelled = 0
    saw_authoritative = False
    while i < len(lines):
        if not is_table_header(lines, i):
            out.append(lines[i])
            i += 1
            continue
        head = cells(lines[i])
        role = roles(head)
        j = table_end(lines, i)
        body = lines[i + 2:j]
        if "reduction" in role:
            out.extend(lines[i:j])
            i = j
            continue
        if "median" in role:
            new = lines[i]
            if not re.search(r"Incremental|增量", new):
                for a, b in (("End-to-end mean speedup", "Incremental mean speedup"),
                             ("Median speedup", "Incremental median speedup"),
                             ("E2E WALL Mean Speedup", "Incremental WALL mean speedup"),
                             ("E2E WALL Median Speedup", "Incremental WALL median speedup"),
                             ("端到端均值提升", "增量均值提升"),
                             ("中位数提升", "增量中位数提升")):
                    new = new.replace(a, b)
            if new != lines[i]:
                relabelled += 1
            out.append(new)
            out.extend(lines[i + 1:j])
            i = j
            continue
        if "e2e" not in role:
            out.extend(lines[i:j])
            i = j
            continue
        saw_authoritative = True
        pairs = []
        for k, r in enumerate(role):
            if r == "param":
                e = next((t for t in range(k + 1, len(role)) if role[t] == "e2e"), None)
                if e is not None:
                    pairs.append((k, e))
        ncol = next((k for k, r in enumerate(role) if r == "n"), None)
        scol = next((k for k, h in enumerate(head) if re.fullmatch(r"Status|状态", h.strip())), None)
        out.append(lines[i])
        out.append(lines[i + 1])
        for line in body:
            c = cells(line)
            if len(c) != len(head):
                out.append(line)
                continue
            touched = False
            for pcol, ecol in pairs:
                p = match_param(c[pcol], lookup)
                if p is None:
                    continue
                g, n = lookup[p]
                c[ecol] = f"{g:.2f}x"
                if ncol is not None and n:
                    c[ncol] = str(n)
                if scol is not None:
                    c[scol] = "target" if g >= 3.5 else "pass" if g >= 2.5 else "below_target"
                touched = True
            if touched:
                updated += 1
                out.append("| " + " | ".join(c) + " |")
            else:
                out.append(line)
        i = j
    inserted = False
    if not saw_authoritative and not any(
            l.strip() in ("## End-to-end results", "## 端到端结果") for l in out):
        k = insert_point(out)
        out[k:k] = section(rows, zh).rstrip("\n").split("\n") + [""]
        inserted = True
    new = "\n".join(out) + "\n"
    if new != text and not dry:
        path.write_text(new)
    return new != text, updated, relabelled, inserted


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    changed = collections.Counter()
    for reftarget, optdir in TARGETS:
        g = gains(a.repo, optdir, reftarget)
        ev = a.repo / "benchmarks" / optdir / "evidence"
        for page in sorted(ev.glob("*/README*.md")):
            cid = page.parent.name
            if cid not in g:
                changed["no_csv_rows"] += 1
                print("  NO CSV ROWS:", optdir, cid, page.name)
                continue
            did, upd, rel, ins = process(page, g[cid], a.dry_run)
            changed["changed" if did else "unchanged"] += 1
            changed["rows_updated"] += upd
            changed["headers_relabelled"] += rel
            if ins:
                changed["sections_inserted"] += 1
            if not ins and upd == 0 and "## End-to-end results" not in page.read_text() \
                    and "## 端到端结果" not in page.read_text():
                changed["authoritative_table_unmatched"] += 1
                print("  UNMATCHED:", optdir, cid, page.name)
    print(dict(changed))


if __name__ == "__main__":
    main()
