#!/usr/bin/env python3
"""Render adopted optimization CSVs without requiring historical archives."""
import csv
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
from check_evidence_size import check as check_evidence_size
from generate_benchmark_overview import generate as generate_overview
from estimated_cycles import estimated_cycles

ROOT = Path(__file__).resolve().parents[1]


def render(directory):
    with (directory / "comparison.csv").open(newline="") as handle:
        reader = csv.DictReader(handle)
        fields = list(reader.fieldnames or ())
        rows = list(reader)
    if not rows:
        raise ValueError(f"Empty performance table: {directory}")
    identities = [(r["candidate_id"], r["parameter"], r["backend"], r["api"],
                   r["operation"]) for r in rows]
    if len(set(identities)) != len(identities):
        raise ValueError(f"Duplicate performance entries: {directory}")
    candidates = {r["candidate_id"] for r in rows}
    parameters = {(r["candidate_id"], r["parameter"]) for r in rows}
    counts = Counter(r["category"] for r in rows)
    platform = "aarch64" if directory.name.endswith("aarch64") else "rva23"
    title = "AArch64" if platform == "aarch64" else "RVA23"
    cycles_enabled = platform == "aarch64"
    if cycles_enabled:
        config = json.loads((directory.parent / "overview-frequencies.json").read_text())
        value = config[platform]["frequency_ghz"]
        frequency = Decimal(value) if value is not None else None
        if frequency is not None and (not frequency.is_finite() or frequency <= 0):
            raise ValueError(f"Invalid estimation frequency: {platform}")
        for metric in ("mean", "median"):
            field = f"{metric}_cycles_estimated"
            if field not in fields:
                fields.append(field)
            for row in rows:
                measured = row.get("status", "pass") == "pass" and int(row["samples"]) > 0
                row[field] = estimated_cycles(row[f"{metric}_us"], frequency) if measured else ""
        with (directory / "comparison.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"{directory / 'comparison.csv'}: {len(candidates)} candidates, "
              f"{len(parameters)} parameters, {len(rows)} rows")
        return
    lines = [
        f"# {title} 优化完整性能表", "",
        "[完整 CSV](comparison.csv) · [环境与验证说明](README.md)", "",
        f"当前采用实现共 {len(candidates)} 个候选、{len(parameters)} 个参数、"
        f"{len(rows)} 行操作统计。耗时单位 ms；N 为该操作的实测样本数。"
        "各行后端、接口及其余统计量见 CSV。", "",
    ]
    if cycles_enabled:
        lines += [f"均值、中位数的估算 cycles = 对应 µs × {frequency} GHz × 1000；"
        "µs 按 6 位小数计算，结果四舍五入到整数。"
        "mean_cycles_estimated、median_cycles_estimated 均为频率估算值，"
        "不是硬件计数器实测。"
        "ARM 使用 M4 Pro 性能核的假定频率，原测量未绑核且未记录实际运行频率。"
        "频率及依据见 [配置](../overview-frequencies.json)。", ""]
    for category in sorted(counts):
        headers = ["候选", "算法", "参数", "操作", "均值 ms", "中位数 ms"]
        if cycles_enabled:
            headers += ["均值 cycles（估算）", "中位数 cycles（估算）"]
        headers.append("N")
        lines += [f"## {category}", "", "| " + " | ".join(headers) + " |",
                  "|" + "|".join(["---"] * 4 + ["---:"] * (len(headers) - 4)) + "|"]
        for row in sorted((r for r in rows if r["category"] == category),
                          key=lambda r: (r["candidate_id"], r["parameter"], r["operation"])):
            text = [row[k].replace("|", "\\|") for k in
                    ("candidate_id", "algorithm", "parameter", "operation")]
            text += [f'{float(row[k]) / 1000:.6f}' for k in ("mean_us", "median_us")]
            if cycles_enabled:
                text += [row[k] for k in ("mean_cycles_estimated", "median_cycles_estimated")]
            text += [row["samples"]]
            lines.append("| " + " | ".join(text) + " |")
        lines.append("")
    path = directory / "COMPARISON.md"
    content = "\n".join(lines)
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.write_text(content, encoding="utf-8")
    print(f"{path}: {len(candidates)} candidates, {len(parameters)} parameters, {len(rows)} rows")


if __name__ == "__main__":
    check_evidence_size(ROOT)
    for target in ("aarch64", "rva23"):
        render(ROOT / f"benchmarks/ngcc-opt-{target}")
    generate_overview(ROOT)
