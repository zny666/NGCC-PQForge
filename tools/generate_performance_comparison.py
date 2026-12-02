#!/usr/bin/env python3
"""Generate complete candidate comparison tables from verified published samples."""
import argparse
import collections
import csv
import json
import math
from pathlib import Path
import statistics

from benchmark_all import sha

ORDER = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}
LABELS = {"kem": "KEM", "sign": "签名", "kex": "密钥交换", "hash": "哈希"}


def candidate_id(row):
    if row["kind"] == "ngcc":
        return row["id"]
    if row["id"].startswith("scloudplus-"):
        return "kem-35"
    if row["id"].startswith("mamba-frost-"):
        return "kem-20"
    raise ValueError("unknown integrated candidate: " + row["id"])


def stats(values):
    if not values or not all(isinstance(v, (int, float)) and math.isfinite(v) and v >= 0 for v in values):
        raise ValueError("invalid operation samples")
    return {"samples": len(values), "mean_us": statistics.mean(values) / 1000,
            "median_us": statistics.median(values) / 1000,
            "p95_us": sorted(values)[math.ceil(.95 * len(values)) - 1] / 1000,
            "stdev_us": statistics.stdev(values) / 1000 if len(values) > 1 else 0,
            "min_us": min(values) / 1000, "max_us": max(values) / 1000,
            "zero_duration_samples": values.count(0)}


def generate(baseline_path, recheck_path, inventory_path, output):
    baseline = json.loads(Path(baseline_path).read_text())
    recheck = json.loads(Path(recheck_path).read_text())
    inventory = {r["id"]: r for r in json.loads(Path(inventory_path).read_text())["candidates"] if r["included"]}
    if (recheck["status"] != "complete" or not recheck["repair_processes_restored"] or
            recheck["baseline_sha256"] != sha(baseline_path)):
        raise ValueError("repeat results do not bind the completed baseline")
    statuses = baseline["statuses"]
    if len(statuses) != 619 or len({r["key"] for r in statuses}) != 619:
        raise ValueError("baseline must retain 619 unique profiles")
    if {candidate_id(row) for row in statuses} != set(inventory) or len(inventory) != 119:
        raise ValueError("comparison must cover all 119 candidates")
    records = {r["key"]: r for r in baseline["records"]}
    repeated = collections.defaultdict(list)
    for record in recheck["records"]:
        if not record["fixed_input"]:
            repeated[record["id"]].append(record)
    if set(repeated) != {"sign-26", "kem-12", "sign-18", "scloudplus-ngcc2026-128-aes"}:
        raise ValueError("unexpected repeat target set")
    rows, profiles = [], []
    for status in statuses:
        identity = candidate_id(status)
        category = inventory[identity]["type"]
        if category not in ORDER:
            raise ValueError("unknown algorithm category")
        parameter = (Path(status["module"]).stem.removeprefix("lib") if status.get("module") else status["instance"])
        base = {
            "category": category, "candidate_id": identity, "algorithm": inventory[identity]["name"],
            "parameter": parameter, "backend": status.get("backend", "未测量"),
            "api": status.get("api", "reference"), "key": status["key"],
            "status": status["status"], "profile_origin": status.get("profile_origin", "author"),
            "source": "20261202-baseline", "reason": status.get("reason", status.get("error", "")),
        }
        profile = {**base, "statistics": {}}
        if status["status"] != "pass":
            rows.append({**base, "operation": "not_measured", "samples": 0})
            profiles.append(profile)
            continue
        original = records[status["key"]]
        raw = original["data"]
        if raw["validation"] != "pass":
            raise ValueError("unvalidated baseline data")
        samples, cpu_samples = raw["measurements"], None
        matches = [r for r in repeated.get(status["id"], []) if
                   (r.get("module") == status.get("module") if status["kind"] == "ngcc" else
                    status.get("api") == "evp" and status.get("backend") == "scalar")]
        if matches:
            if len(matches) != 3 or {r["batch"] for r in matches} != {1, 2, 3}:
                raise ValueError("repeat target needs three complete batches")
            matches.sort(key=lambda row: row["batch"])
            if any(r["data"]["samples"] != 30 or r["data"]["validation"] != "pass" for r in matches):
                raise ValueError("repeat target needs three verified 30-sample batches")
            if any(r["data"]["actual_backend"] != original["backend"] or
                   r["data"].get("id", r["data"].get("algorithm")) != original["id"] for r in matches):
                raise ValueError("repeat backend/algorithm identity changed")
            if status["kind"] == "ngcc" and any(r["module_sha256"] != original["module_sha256"] for r in matches):
                raise ValueError("repeat algorithm module changed")
            samples = [sample for r in matches for sample in r["data"]["measurements"]]
            cpu_samples = [sample for r in matches for sample in r["data"]["cpu_measurements"]]
            base["source"] = profile["source"] = "20261203-recheck-3x30"
        operations = set(samples[0])
        if any(set(row) != operations for row in samples):
            raise ValueError("inconsistent operation samples")
        for operation in sorted(operations):
            values = [sample[operation] for sample in samples]
            record = {
                **base, "api_parameter_label": original["instance"], "operation": operation, **stats(values),
                "message_bytes": raw.get("message_bytes"), "timer": raw["timer"],
                "timer_resolution_ns": raw["timer_resolution_ns"],
            }
            record["timing_status"] = ("below_clock_resolution" if record["median_us"] == 0 else
                                       "contains_zero_duration_samples" if record["zero_duration_samples"] else "measured")
            if category == "hash" and operation == "hash":
                for name in ("mean", "median"):
                    value = record[name + "_us"]
                    record["throughput_" + name + "_bytes_per_second"] = raw["message_bytes"] * 1e6 / value if value else None
            if cpu_samples is not None:
                if any(set(sample) != operations for sample in cpu_samples):
                    raise ValueError("unpaired repeat CPU samples")
                cpu = stats([sample[operation] for sample in cpu_samples])
                record.update({name + "_cpu_us": cpu[name + "_us"] for name in
                               ("mean", "median", "p95", "stdev", "min", "max")})
                record["cpu_timer"] = matches[0]["data"]["cpu_timer"]
                record["cpu_timer_resolution_ns"] = matches[0]["data"]["cpu_timer_resolution_ns"]
            rows.append(record)
            profile["statistics"][operation] = record
        profile["samples"] = len(samples)
        profiles.append(profile)
    if len(rows) != 1797 or len(profiles) != 619:
        raise ValueError("comparison operation/profile coverage differs")
    profiles.sort(key=lambda r: (ORDER[r["category"]], r["candidate_id"], r["parameter"], r["api"], r["backend"]))
    rows.sort(key=lambda r: (ORDER[r["category"]], r["candidate_id"], r["parameter"], r["api"], r["backend"], r["operation"]))
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    first = ["category", "candidate_id", "algorithm", "parameter", "backend", "api", "operation",
             "status", "samples", "mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us", "source"]
    fields = first + sorted({key for row in rows for key in row} - set(first))
    with (output / "comparison.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    text = [
        "# 全部候选性能对比", "",
        "**覆盖全部 119 个候选、619 个参数/后端/接口条目。** 610 项有成功采样，5 项按范围排除，4 项官方受限。",
        "", "每个耗时单元格为 **均值 / 中位数，单位 ms**，均值放在前。CSV 保留逐操作的均值、中位数、P95、标准差、最大/最小值、样本数及数据来源，耗时单位为 µs。",
        "", "四个已复测条目使用三批共 90 次测量，其他条目沿用原始基线。固定输入的 Scloud+ 对照单独保留在复测报告中，未混入普通新密钥采样。原始基线文件不变。",
        "", "环境：Apple M4 Pro/macOS，单线程执行、未硬绑核。参考接口与 native/EVP 的实现和编译配置分别记录；实验参数明确标注，不据参数名称推定安全等级。",
        "", "[下载完整 CSV](comparison.csv) · [原始全量样本](results/20261202-macos-reference/performance.json) · [追加复测及 CPU 对照](results/20261203-macos-recheck/README.md)", "",
    ]
    operation_groups = {"kem": [("keygen", "密钥生成"), ("encaps", "封装"), ("decaps", "解封装")],
                        "sign": [("keygen", "密钥生成"), ("sign", "签名"), ("verify", "验签")],
                        "kex": [("complete_protocol", "完整协议")], "hash": [("hash", "哈希")]}
    def cell(value):
        return str(value).replace("|", "\\|").replace("\n", " ")
    for category in ORDER:
        selected = [row for row in profiles if row["category"] == category]
        text += [f"## {LABELS[category]}（{len(selected)} 条目）", ""]
        columns = ["候选", "参数", "后端 / 接口", "状态", "N"]
        columns += [label for _, label in operation_groups[category]]
        columns += ["来源 / 说明"]
        text += ["| " + " | ".join(columns) + " |", "|" + "|".join(["---"] * len(columns)) + "|"]
        for profile in selected:
            origin = "复测 3×30" if profile["source"] != "20261202-baseline" else "原始基线"
            if profile["profile_origin"] == "experimental":
                origin += "；实验参数"
            if profile["reason"]:
                origin += "；" + profile["reason"]
            values = [profile["candidate_id"] + " " + profile["algorithm"], profile["parameter"],
                      profile["backend"] + " / " + profile["api"], profile["status"], profile.get("samples", 0)]
            for operation, _ in operation_groups[category]:
                stat = profile["statistics"].get(operation)
                values.append(f"{stat['mean_us']/1000:.6g} / {stat['median_us']/1000:.6g}" if stat else "—")
            values.append(origin)
            text.append("| " + " | ".join(cell(value) for value in values) + " |")
        text += [""]
    text += ["排除项和受限项的耗时为空，不能解释为零耗时。KEX 的各轮、初始化和导出步骤详列于 CSV；极短步骤按计时分辨率受限解读。", "",
             "复测的三个 NGCC 条目重复同一组 30 个种子案例，90 次测量不代表 90 个独立随机输入。", "",
             f"生成来源 SHA-256：原始全量 JSON `{sha(baseline_path)}`；复测 JSON `{sha(recheck_path)}`。", ""]
    (output / "COMPARISON.md").write_text("\n".join(text), encoding="utf-8")
    return {"candidates": len(inventory), "profiles": len(profiles), "operation_rows": len(rows),
            "statuses": dict(collections.Counter(row["status"] for row in profiles)),
            "updated_profiles": sum(row["source"] != "20261202-baseline" for row in profiles)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    repo = Path(__file__).resolve().parents[1]
    parser.add_argument("--baseline", type=Path, default=repo / "benchmarks/results/20261202-macos-reference/performance.json")
    parser.add_argument("--recheck", type=Path, default=repo / "benchmarks/results/20261203-macos-recheck/performance.json")
    parser.add_argument("--inventory", type=Path, default=repo / "metadata/ngcc/candidates.json")
    parser.add_argument("--output", type=Path, default=repo / "benchmarks")
    a = parser.parse_args()
    print(json.dumps(generate(a.baseline, a.recheck, a.inventory, a.output), indent=2))


if __name__ == "__main__":
    main()
