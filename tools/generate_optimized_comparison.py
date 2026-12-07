#!/usr/bin/env python3
"""Render adopted optimization CSVs without requiring historical archives."""
import csv
from collections import Counter
from pathlib import Path
from check_evidence_size import check as check_evidence_size
from generate_benchmark_overview import generate as generate_overview

ROOT = Path(__file__).resolve().parents[1]


def render(directory):
    with (directory / "comparison.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"Empty performance table: {directory}")
    identities = [(r["candidate_id"], r["parameter"], r["backend"], r["api"],
                   r["operation"]) for r in rows]
    if len(set(identities)) != len(identities):
        raise ValueError(f"Duplicate performance entries: {directory}")
    candidates = {r["candidate_id"] for r in rows}
    parameters = {(r["candidate_id"], r["parameter"]) for r in rows}
    counts = Counter(r["category"] for r in rows)
    title = "AArch64" if directory.name.endswith("aarch64") else "RVA23"
    lines = [
        f"# {title} 优化完整性能表", "",
        "[完整 CSV](comparison.csv) · [环境与验证说明](README.md)", "",
        f"当前采用实现共 {len(candidates)} 个候选、{len(parameters)} 个参数、"
        f"{len(rows)} 行操作统计。耗时单位 ms；N 为该操作的实测样本数。"
        "各行后端、接口及其余统计量见 CSV。", "",
    ]
    for category in sorted(counts):
        lines += [f"## {category}", "",
                  "| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |",
                  "|---|---|---|---|---:|---:|---:|"]
        for row in sorted((r for r in rows if r["category"] == category),
                          key=lambda r: (r["candidate_id"], r["parameter"], r["operation"])):
            text = [row[k].replace("|", "\\|") for k in
                    ("candidate_id", "algorithm", "parameter", "operation")]
            text += [f'{float(row[k]) / 1000:.6f}' for k in ("mean_us", "median_us")]
            text += [row["samples"]]
            lines.append("| " + " | ".join(text) + " |")
        lines.append("")
    path = directory / "COMPARISON.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"{path}: {len(candidates)} candidates, {len(parameters)} parameters, {len(rows)} rows")


if __name__ == "__main__":
    check_evidence_size(ROOT)
    for target in ("aarch64", "rva23"):
        render(ROOT / f"benchmarks/ngcc-opt-{target}")
    generate_overview(ROOT)
