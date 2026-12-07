#!/usr/bin/env python3
"""Update adopted optimization CSVs and platform documentation."""
import csv
from decimal import Decimal
import json
from pathlib import Path
from check_evidence_size import check as check_evidence_size
from generate_benchmark_overview import generate as generate_overview
from estimated_cycles import estimated_cycles
from documentation_languages import write_document_pair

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
        f"# {title} 优化性能 CSV 说明", "",
        "[完整 CSV](comparison.csv) · [环境与验证说明](README.md)", "",
        f"当前采用实现共 {len(candidates)} 个候选、{len(parameters)} 个参数、"
        f"{len(rows)} 行操作统计。完整数据见 CSV。", "",
        "CSV 耗时单位为 µs，包含均值、中位数、P95、标准差、最小值、最大值"
        "与实测样本数；后端和接口由各行的 backend、api 字段标识。", "",
        "测量环境与验证口径见[环境与验证说明](README.md)。", "",
    ]
    english = [
        f"# {title} optimized performance CSV guide", "",
        "[Complete CSV](comparison.csv) · [Environment and validation notes](README.md)", "",
        f"The currently adopted implementations cover {len(candidates)} candidates, "
        f"{len(parameters)} parameters, and {len(rows)} operation statistics rows. "
        "See the CSV for the complete data.", "",
        "CSV times are in µs and include mean, median, P95, standard deviation, "
        "minimum, maximum, and measured sample count. Each row's backend and API "
        "are identified by the backend and api fields.", "",
        "See the [environment and validation notes](README.md) for measurement "
        "conditions and validation scope.", "",
    ]
    path = directory / "COMPARISON.md"
    content = "\n".join(lines)
    write_document_pair(path, content, "\n".join(english))
    print(f"{path}: {len(candidates)} candidates, {len(parameters)} parameters, {len(rows)} rows")


if __name__ == "__main__":
    check_evidence_size(ROOT)
    for target in ("aarch64", "rva23"):
        render(ROOT / f"benchmarks/ngcc-opt-{target}")
    generate_overview(ROOT)
