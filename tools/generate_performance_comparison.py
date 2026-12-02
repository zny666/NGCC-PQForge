#!/usr/bin/env python3
"""Render the complete comparison from the single final performance dataset."""
import argparse
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import statistics

ORDER = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}
LABELS = {"kem": "KEM", "sign": "签名", "kex": "密钥交换", "hash": "哈希"}


def candidate_id(row):
    if row["kind"] == "ngcc":
        return row["id"]
    if row["id"].startswith("scloudplus-"):
        return "kem-35"
    if row["id"].startswith("mamba-frost-"):
        return "kem-20"
    raise ValueError("unknown integrated candidate")


def display_label(value):
    value = value.replace("-PQForge-Wide-v1", "（实验）")
    value = re.sub(r"[-_][vV]\d+(?=[-_]|$)", "", value)
    return value


def stats(values):
    if not values or not all(isinstance(v, (int, float)) and math.isfinite(v) and v >= 0 for v in values):
        raise ValueError("invalid operation samples")
    return {"samples": len(values), "mean_us": statistics.mean(values) / 1000,
            "median_us": statistics.median(values) / 1000,
            "p95_us": sorted(values)[math.ceil(.95 * len(values)) - 1] / 1000,
            "stdev_us": statistics.stdev(values) / 1000 if len(values) > 1 else 0,
            "min_us": min(values) / 1000, "max_us": max(values) / 1000,
            "zero_duration_samples": values.count(0)}


def generate(data_path, inventory_path, output):
    data = json.loads(Path(data_path).read_text())
    inventory = {r["id"]: r for r in json.loads(Path(inventory_path).read_text())["candidates"] if r["included"]}
    statuses = data["statuses"]
    if len(statuses) != 619 or len({r["key"] for r in statuses}) != 619:
        raise ValueError("final data must retain 619 unique profiles")
    if len(inventory) != 119 or {candidate_id(r) for r in statuses} != set(inventory):
        raise ValueError("comparison must cover all 119 candidates")
    records = {r["key"]: r for r in data["records"]}
    if len(records) != 610 or set(records) != {r["key"] for r in statuses if r["status"] == "pass"}:
        raise ValueError("successful records do not match statuses")
    rows, profiles = [], []
    for status in statuses:
        identity = candidate_id(status)
        category = inventory[identity]["type"]
        if category not in ORDER:
            raise ValueError("unknown category")
        if status.get("module"):
            parameter = display_label(Path(status["module"]).stem.removeprefix("lib"))
        else:
            parameter = status["id"].split("-ngcc2026-", 1)[-1].upper().replace("APIPKC", "API_PKC")
        note = "实验参数" if status.get("profile_origin") == "experimental" else ""
        if status["status"] == "restricted":
            note = "官方参数受限"
        elif status["status"] == "excluded":
            note = "仅源码与功能集成" if status["id"] == "sign-32" else "暂不采集性能"
        base = {"category": category, "candidate_id": identity,
                "algorithm": display_label(inventory[identity]["name"]), "parameter": parameter,
                "backend": status.get("backend", "未测量"), "api": status.get("api", "reference"),
                "status": status["status"], "note": note}
        profile = {**base, "statistics": {}}
        if status["status"] != "pass":
            rows.append({**base, "operation": "not_measured", "samples": 0})
            profiles.append(profile)
            continue
        record = records[status["key"]]
        raw = record["data"]
        digest = hashlib.sha256(json.dumps(raw, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        if digest != record["data_sha256"] or raw["validation"] != "pass":
            raise ValueError("final sample integrity mismatch")
        samples, cpu_samples = raw["measurements"], raw.get("cpu_measurements")
        if len(samples) != raw["samples"] or len(samples) != record["samples"]:
            raise ValueError("sample count mismatch")
        operations = set(samples[0])
        if any(set(sample) != operations for sample in samples):
            raise ValueError("inconsistent operation samples")
        for operation in sorted(operations):
            row = {**base, "operation": operation, **stats([s[operation] for s in samples]),
                   "message_bytes": raw.get("message_bytes"), "timer": raw["timer"],
                   "timer_resolution_ns": raw["timer_resolution_ns"]}
            row["timing_status"] = ("below_clock_resolution" if row["median_us"] == 0 else
                                   "contains_zero_duration_samples" if row["zero_duration_samples"] else "measured")
            if category == "hash":
                for name in ("mean", "median"):
                    value = row[name + "_us"]
                    row["throughput_" + name + "_bytes_per_second"] = raw["message_bytes"] * 1e6 / value if value else None
            if cpu_samples is not None:
                if len(cpu_samples) != len(samples) or any(set(s) != operations for s in cpu_samples):
                    raise ValueError("unpaired CPU samples")
                cpu = stats([s[operation] for s in cpu_samples])
                row.update({name + "_cpu_us": cpu[name + "_us"] for name in ("mean", "median", "p95", "stdev", "min", "max")})
                row.update(cpu_timer=raw["cpu_timer"], cpu_timer_resolution_ns=raw["cpu_timer_resolution_ns"])
            rows.append(row)
            profile["statistics"][operation] = row
        profile["samples"] = len(samples)
        profiles.append(profile)
    profile_identity = lambda r: (r["candidate_id"], r["parameter"], r["backend"], r["api"])
    if len(rows) != 1797 or len({profile_identity(r) for r in profiles}) != 619:
        raise ValueError("comparison coverage or display identities differ")
    sort_key = lambda r: (ORDER[r["category"]], *profile_identity(r))
    profiles.sort(key=sort_key)
    rows.sort(key=lambda r: (*sort_key(r), r["operation"]))
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    first = ["category", "candidate_id", "algorithm", "parameter", "backend", "api", "operation",
             "status", "samples", "mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"]
    fields = first + sorted({k for r in rows for k in r} - set(first))
    with (output / "comparison.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader(); writer.writerows(rows)
    text = ["# 全部候选性能对比", "",
            "**全部 119 个候选、619 个参数/后端/接口条目的最终结果。** 610 项有成功采样，5 项按范围排除，4 项官方受限。", "",
            "耗时单元格为 **均值 / 中位数，单位 ms**。CSV 保留所有操作的均值、中位数、P95、标准差、最大/最小值和样本数，单位 µs。", "",
            "环境：Apple M4 Pro/macOS，单线程执行、未硬绑核。实验参数单独标识；参数名称不直接作为安全等级声明。", "",
            "[完整 CSV](comparison.csv) · [样本与证据](results/final/performance.json) · [数据质量](results/final/data-quality.md)", ""]
    groups = {"kem": [("keygen", "密钥生成"), ("encaps", "封装"), ("decaps", "解封装")],
              "sign": [("keygen", "密钥生成"), ("sign", "签名"), ("verify", "验签")],
              "kex": [("complete_protocol", "完整协议")], "hash": [("hash", "哈希")]}
    for category in ORDER:
        selected = [r for r in profiles if r["category"] == category]
        text += [f"## {LABELS[category]}（{len(selected)} 条目）", ""]
        headings = ["候选", "参数", "后端 / 接口", "状态", "N"] + [label for _, label in groups[category]] + ["说明"]
        text += ["| " + " | ".join(headings) + " |", "|" + "|".join(["---"] * len(headings)) + "|"]
        for profile in selected:
            values = [profile["candidate_id"] + " " + profile["algorithm"], profile["parameter"],
                      profile["backend"] + " / " + profile["api"], profile["status"], profile.get("samples", 0)]
            for operation, _ in groups[category]:
                stat = profile["statistics"].get(operation)
                values.append(f"{stat['mean_us']/1000:.6g} / {stat['median_us']/1000:.6g}" if stat else "—")
            values.append(profile["note"])
            text.append("| " + " | ".join(str(v).replace("|", "\\|").replace("\n", " ") for v in values) + " |")
        text += [""]
    text += ["未测量和受限项的耗时为空。KEX 各轮及导出步骤在 CSV 中保留；极短步骤按计时分辨率受限解读。", "",
             "部分 NGCC 参数的 90 次测量重复了 30 种输入案例，不等同于 90 个独立随机输入。", ""]
    (output / "COMPARISON.md").write_text("\n".join(text), encoding="utf-8")
    return {"candidates": 119, "profiles": 619, "operation_rows": 1797,
            "samples": sum(r.get("samples", 0) for r in profiles),
            "statuses": dict(collections.Counter(r["status"] for r in profiles))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    repo = Path(__file__).resolve().parents[1]
    parser.add_argument("--data", type=Path, default=repo / "benchmarks/results/final/performance.json")
    parser.add_argument("--inventory", type=Path, default=repo / "metadata/ngcc/candidates.json")
    parser.add_argument("--output", type=Path, default=repo / "benchmarks")
    a = parser.parse_args()
    print(json.dumps(generate(a.data, a.inventory, a.output), indent=2))


if __name__ == "__main__":
    main()
