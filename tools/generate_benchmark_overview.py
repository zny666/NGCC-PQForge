#!/usr/bin/env python3
"""Join published platform baselines and adopted optimization means."""
import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
from generate_performance_comparison import display_label

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ("category", "candidate_id", "algorithm", "parameter", "backend", "api", "operation")
PLATFORMS = ("aarch64", "rva23", "x86_64")
FIELDS = [*IDENTITY, *(f"{p}_{metric}" for p in PLATFORMS
                     for metric in ("baseline_us", "best_us", "speedup",
                                    "baseline_cycles_estimated", "best_cycles_estimated"))]
ORDER = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}
OPERATIONS = {"keygen": 0, "encaps": 1, "decaps": 2, "sign": 1, "verify": 2,
              "init_a": 0, "init_b": 1, "pass_1": 2, "pass_2": 3, "pass_3": 4,
              "pass_4": 5, "derive_a": 6, "derive_b": 7, "complete_protocol": 8,
              "hash": 0, "end_to_end": 9, "not_measured": 10}
REQUIRED = {"kem": ("keygen", "encaps", "decaps"),
            "sign": ("keygen", "sign", "verify"),
            "kex": ("complete_protocol",), "hash": ("hash",)}
BACKENDS = {"aarch64": "AArch64_Assembly", "rva23": "RVA23_Assembly",
            "x86_64": "X86_64_Assembly"}


def key(row):
    return tuple(row[field] for field in ("candidate_id", "parameter", "api", "operation"))


def mean(row):
    if row.get("status", "pass") != "pass" or not row.get("mean_us"):
        return None
    if not row.get("samples") or int(row["samples"]) <= 0:
        return None
    value = Decimal(row["mean_us"])
    if not value.is_finite() or value < 0:
        raise ValueError(f"Invalid mean_us: {key(row)}")
    return value


def load(path, backend, aliases=None):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = set((*IDENTITY, "mean_us", "samples")) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path}: missing fields {sorted(missing)}")
        rows = list(reader)
    result = {}
    for row in rows:
        row = dict(row)
        row["parameter"] = (aliases or {}).get(
            (row["candidate_id"], row["parameter"], row["api"]), row["parameter"])
        if row["backend"] != backend:
            raise ValueError(f"{path}: unexpected backend {row['backend']}")
        identity = key(row)
        if identity in result:
            raise ValueError(f"{path}: duplicate identity {identity}")
        result[identity] = dict(row, value=mean(row))
    grouped = {}
    for identity, row in list(result.items()):
        grouped.setdefault(identity[:3], {})[row["operation"]] = row
    for identity, ops in grouped.items():
        if "end_to_end" in ops:
            continue
        sample = next(iter(ops.values()))
        required = REQUIRED[sample["category"]]
        if not all(op in ops for op in required):
            continue
        values = [ops[op]["value"] for op in required]
        value = sum(values, Decimal(0)) if all(v is not None for v in values) else None
        result[(*identity, "end_to_end")] = dict(sample, operation="end_to_end", value=value)
    return result


def parameter_aliases(path, baseline):
    """Resolve display-only renames using recorded reference instances and means."""
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    aliases, targets = {}, {}
    for row in data.get("summary") or []:
        identity, instance = row.get("id"), row.get("instance")
        if not identity or not instance or row.get("mean_us") is None:
            continue
        label = display_label(instance)
        if instance == label:
            continue
        api = row.get("api", "reference")
        control = baseline.get((identity, label, api, row.get("operation")))
        if not control or control["value"] is None:
            continue
        if control["value"].quantize(Decimal("0.000001")) != Decimal(
                str(row["mean_us"])).quantize(Decimal("0.000001")):
            raise ValueError(f"Reference alias mean mismatch: {identity}, {instance}")
        source, target = (identity, instance, api), (identity, label, api)
        if target in targets and targets[target] != source:
            raise ValueError(f"Ambiguous reference alias: {target}")
        aliases[source] = label
        targets[target] = source
    return aliases


def number(value):
    return "" if value is None else f"{value:.6f}"


def estimated_cycles(us, frequency):
    if us in ("", None) or frequency is None:
        return ""
    value = Decimal(us).quantize(Decimal("0.000001"))
    if not value.is_finite() or value < 0:
        raise ValueError(f"Invalid cycle estimation time: {us}")
    return str((value * frequency * 1000).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def generate(root=ROOT):
    directory = root / "benchmarks"
    frequency_config = json.loads((directory / "overview-frequencies.json").read_text())
    frequencies = {}
    for platform in PLATFORMS:
        value = frequency_config[platform]["frequency_ghz"]
        frequency = Decimal(value) if value is not None else None
        if frequency is not None and (not frequency.is_finite() or frequency <= 0):
            raise ValueError(f"Invalid estimation frequency: {platform}")
        frequencies[platform] = frequency
    inputs = {}
    metadata = {}
    for platform in PLATFORMS:
        baseline = load(directory / "ngcc" / platform / "comparison.csv",
                        "Reference_Implementation")
        aliases = parameter_aliases(directory / "data" / platform / "performance.json", baseline)
        adopted = load(directory / f"ngcc-opt-{platform}" / "comparison.csv",
                       BACKENDS[platform], aliases)
        inputs[platform] = (baseline, adopted)
        for table in (baseline, adopted):
            for identity, row in table.items():
                existing = metadata.get(identity)
                if existing and existing["category"] != row["category"]:
                    raise ValueError(f"Inconsistent category: {identity}")
                metadata.setdefault(identity, row)
    # Reference labels are authoritative; display-name abbreviations are not join keys.
    for baseline, _ in inputs.values():
        for identity, row in baseline.items():
            metadata[identity] = row
    rows = []
    for identity, source in metadata.items():
        row = {field: source[field] for field in IDENTITY}
        row["backend"] = "Reference_Implementation"
        for platform, (baseline, adopted) in inputs.items():
            old = baseline.get(identity, {}).get("value")
            best = adopted.get(identity, {}).get("value")
            ratio = old / best if old is not None and best is not None and best > 0 else None
            row.update({f"{platform}_baseline_us": number(old),
                        f"{platform}_best_us": number(best),
                        f"{platform}_speedup": "" if ratio is None else f"{number(ratio)}x"})
            for kind in ("baseline", "best"):
                us = row[f"{platform}_{kind}_us"]
                frequency = frequencies[platform]
                row[f"{platform}_{kind}_cycles_estimated"] = estimated_cycles(us, frequency)
        rows.append(row)
    rows.sort(key=lambda row: (ORDER[row["category"]], row["candidate_id"], row["parameter"],
                              row["api"], OPERATIONS.get(row["operation"], 99), row["operation"]))
    csv_path = directory / "overview.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    counts = {platform: {
        "baseline": sum(bool(row[f"{platform}_baseline_us"]) for row in rows),
        "optimized": sum(bool(row[f"{platform}_best_us"]) for row in rows),
        "paired": sum(bool(row[f"{platform}_speedup"]) for row in rows)}
        for platform in PLATFORMS}
    labels = {"aarch64": "ARM / AArch64", "rva23": "RVA23", "x86_64": "x86_64"}
    environment = {"aarch64": "Apple M4 Pro / macOS",
                   "rva23": "SpacemiT K3 / RVA23U64 子集 / VLEN=256",
                   "x86_64": "待实测"}
    lines = [
        "# 三平台性能 Overview", "",
        "[完整 CSV](overview.csv) · [各平台数据入口](README.md)", "",
        f"覆盖 {len({r['candidate_id'] for r in rows})} 个候选、"
        f"{len({(r['candidate_id'], r['parameter']) for r in rows})} 个参数、"
        f"{len(rows)} 行操作；共 22 列（7 列标识 + 三平台各 5 列）。", "",
        "耗时采用均值，单位 µs。优化倍数 = 同平台 baseline_us / best_us，speedup 数值以 x 为后缀表示倍数。", "",
        "`best_us` 使用当前优化主表中最终采用实现的均值，表示当前发布的优化结果；"
        "单次样本的最小耗时另见各平台 CSV 的 min_us。"
        "倍数小于 1 表示最终采用实现比该平台参考基线慢。", "",
        "前 7 列沿用参考表标识，backend 为 Reference_Implementation；"
        "算法名称使用参考表名称。按 candidate_id、parameter、api、operation 对齐，"
        "各平台优化后端分别是 AArch64_Assembly、RVA23_Assembly、X86_64_Assembly。", "",
        "BIKE 与 WChain 的参数展示名沿用参考表；通过原始参考数据中的 instance 与均值核对"
        "其版本标签省略关系，合并同一参数的优化结果。", "",
        "缺少实测、被排除或受限的数值留空；baseline 或 best 缺失、best 为 0 时倍数留空。"
        "x86_64 当前尚无已发布的参考及优化性能数据，各数值列均留空。"
        "未发布优化的参数只展示已有 baseline，不填充推测的优化结果。", "",
        "end_to_end 的参考均值：KEM 为 keygen + encaps + decaps，签名为 keygen + sign + verify，"
        "密钥交换取 complete_protocol，哈希取 hash；任一必要操作缺失或未测量时留空。"
        "优化主表存在 end_to_end 时直接使用原值，缺失时才按上述规则汇总。", "",
        "cycles_estimated 列为频率估算值：cycles = mean_us × frequency_ghz × 1000，"
        "按表中 µs 计算并四舍五入到整数。baseline 与优化结果使用相同的平台频率。"
        "频率配置见 [overview-frequencies.json](overview-frequencies.json)。"
        "正式算法采集未记录硬件 cycle 数（原始 cycles 为 null），本表的估算值不是硬件计数器实测。", "",
        "ARM 按 M4 Pro 性能核 4.5 GHz 假定频率估算，"
        "[频率参考](https://www.notebookcheck.net/Apple-M4-Pro-14-cores-Processor-Benchmarks-and-Specs.915303.0.html)。"
        "原测量未绑核、未记录有效频率，可能调频或运行于不同核心，因而估算可能偏离实际周期数。"
        "RVA23 按 [K3 测量记录](ngcc-opt-rva23/README.md) 的 2.2 GHz 估算；"
        "x86_64 暂无频率依据，估算值留空。", "",
        "各平台采用自己的参考基线；表内比值比较的是历史参考表与当前采用表，"
        "采样轮次和条件可能不同，配对改动收益见各算法 evidence。", "",
        "| 平台 | 实测环境 | baseline 数值行 | 优化数值行 | 可计算倍数行 |",
        "|---|---|---:|---:|---:|",
    ]
    for platform in PLATFORMS:
        count = counts[platform]
        lines.append(f"| {labels[platform]} | {environment[platform]} | "
                     f"{count['baseline']} | {count['optimized']} | {count['paired']} |")
    lines += ["", "数据源："]
    for platform in PLATFORMS:
        if (directory / "ngcc" / platform / "comparison.csv").exists():
            lines.append(f"- {labels[platform]}：[参考 CSV](ngcc/{platform}/comparison.csv)")
        if (directory / f"ngcc-opt-{platform}" / "comparison.csv").exists():
            lines.append(f"- {labels[platform]}：[采用优化 CSV](ngcc-opt-{platform}/comparison.csv)")
    lines += ["", "生成命令：`python3 tools/generate_benchmark_overview.py`。"
              "`python3 tools/generate_optimized_comparison.py` 同步更新本表。", ""]
    for category in sorted({r["category"] for r in rows}, key=ORDER.get):
        lines += [f"## {category}", "", "| " + " | ".join(FIELDS) + " |",
                  "| " + " | ".join(["---"] * len(IDENTITY) +
                                    ["---:"] * (len(FIELDS) - len(IDENTITY))) + " |"]
        for row in rows:
            if row["category"] == category:
                lines.append("| " + " | ".join(row[field].replace("|", "\\|")
                                             for field in FIELDS) + " |")
        lines.append("")
    (directory / "overview.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Overview: {len(rows)} rows, {len(FIELDS)} columns; platform coverage {counts}")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    generate(parser.parse_args().root)
