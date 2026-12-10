#!/usr/bin/env python3
"""Publish complete CSV statistics and compact notes from the final dataset."""
import argparse
import collections
import csv
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import re
import statistics
from estimated_cycles import estimated_cycles
from documentation_languages import write_document_pair

ORDER = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}

ARCHITECTURES = {"arm64": "aarch64", "aarch64": "aarch64", "x86_64": "x86_64",
                 "AMD64": "x86_64", "amd64": "x86_64", "riscv64": "riscv64"}
SIMD_ARCHITECTURES = {"neon": "aarch64", "avx2": "x86_64", "rvv": "rva23"}


def measured_target(environment):
    architecture = ARCHITECTURES.get(environment["architecture"])
    if architecture == "riscv64":
        profile = environment.get("isa_profile")
        if profile == "RVA23U64":
            return "rva23"
        # A measured subset target (e.g. SpacemiT K3) is acceptable only with the
        # actual ISA string and an explicit list of missing RVA23U64 mandates.
        if (profile == "RVA23U64-subset" and environment.get("isa_actual")
                and environment.get("isa_deviations")):
            return "rva23"
        raise ValueError("RISC-V results require explicit RVA23U64 profile evidence "
                         "or a declared RVA23U64-subset with isa_actual and isa_deviations")
    if architecture not in ("aarch64", "x86_64"):
        raise ValueError("unknown measured architecture")
    return architecture


def write_csv(path, rows):
    first = ["category", "candidate_id", "algorithm", "parameter", "backend", "api", "operation",
             "status", "samples", "mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"]
    if any("mean_cycles_estimated" in row for row in rows):
        first += ["mean_cycles_estimated", "median_cycles_estimated"]
    fields = first + sorted({k for r in rows for k in r} - set(first))
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def environment_label(environment, language="zh"):
    if language == "en":
        return (f"{environment['cpu']}/{environment['os']}, "
                f"{environment['worker_threads']} worker threads, {environment['cpu_affinity']}")
    affinity = "未硬绑核" if environment["cpu_affinity"] == "not pinned" else environment["cpu_affinity"]
    return f"{environment['cpu']}/{environment['os']}，{environment['worker_threads']} 线程执行、{affinity}"


def remove_comparison_markdown(directory):
    for name in ("COMPARISON.md", "COMPARISON-en.md"):
        (directory / name).unlink(missing_ok=True)


def optimized_tables(profiles, rows, environment, output):
    architecture = measured_target(environment)
    optimized = [r for r in profiles if r["backend"] in SIMD_ARCHITECTURES]
    if any(SIMD_ARCHITECTURES[r["backend"]] != architecture for r in optimized):
        raise ValueError("optimized backend does not match measured architecture")
    if not optimized:
        return {}
    selected = []
    for api in sorted({r["api"] for r in optimized}):
        for fast in [r for r in optimized if r["api"] == api]:
            controls = [r for r in profiles if r["candidate_id"] == fast["candidate_id"]
                        and r["parameter"] == fast["parameter"] and r["api"] == api
                        and r["backend"] == "scalar"]
            if len(controls) != 1 or controls[0]["status"] != "pass" or fast["status"] != "pass":
                raise ValueError("optimized profile needs a successful matching scalar control")
            control = controls[0]
            for profile in (control, fast):
                if profile not in selected:
                    selected.append(profile)
    identities = {(r["candidate_id"], r["parameter"], r["backend"], r["api"]) for r in selected}
    selected_rows = [r for r in rows if (r["candidate_id"], r["parameter"], r["backend"], r["api"]) in identities]
    target = output / ("ngcc-opt-" + architecture)
    target.mkdir(parents=True, exist_ok=True)
    write_csv(target / "comparison.csv", selected_rows)
    remove_comparison_markdown(target)
    return {architecture: {"profiles": len(selected), "operation_rows": len(selected_rows)}}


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
    if any(r.get("kind") != "ngcc" or r.get("api") not in (None, "reference") for r in statuses):
        raise ValueError("published performance data must contain reference profiles only")
    if len(statuses) != 589 or len({r["key"] for r in statuses}) != 589:
        raise ValueError("final data must retain 589 unique reference profiles")
    if len(inventory) != 119 or {candidate_id(r) for r in statuses} != set(inventory):
        raise ValueError("comparison must cover all 119 candidates")
    records = {r["key"]: r for r in data["records"]}
    if len(records) != 580 or set(records) != {r["key"] for r in statuses if r["status"] == "pass"}:
        raise ValueError("successful records do not match statuses")
    rows, profiles = [], []
    for status in statuses:
        if status["kind"] == "ngcc" and status["status"] == "pass" and (
                status.get("backend") != "Reference_Implementation" or status.get("api") != "reference"):
            raise ValueError("baseline must use the reference implementation and reference API")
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
                "backend": "Reference_Implementation" if status["kind"] == "ngcc" else status["backend"],
                "api": "reference" if status["kind"] == "ngcc" else status["api"],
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
        if (raw.get("actual_backend") != base["backend"]
                or raw.get("scope") != ("pqforge-reference-api" if status["kind"] == "ngcc" else base["api"] + "-api")
                or raw.get("id", raw.get("algorithm")) != status["id"]):
            raise ValueError("measured backend or API identity differs from the table")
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
    if len(rows) != 1707 or len({profile_identity(r) for r in profiles}) != 589:
        raise ValueError("comparison coverage or display identities differ")
    sort_key = lambda r: (ORDER[r["category"]], *profile_identity(r))
    profiles.sort(key=sort_key)
    rows.sort(key=lambda r: (*sort_key(r), r["operation"]))
    output = Path(output)
    environment = data["evidence"]["environment"]
    architecture = measured_target(environment)
    # Validate architecture before writing any published output.
    if any(SIMD_ARCHITECTURES[r["backend"]] != architecture
           for r in profiles if r["backend"] in SIMD_ARCHITECTURES):
        raise ValueError("optimized backend does not match measured architecture")
    output.mkdir(parents=True, exist_ok=True)
    baseline_identities = {(candidate_id(r), display_label(Path(r["module"]).stem.removeprefix("lib")))
                           for r in statuses if r["kind"] == "ngcc"}
    profiles = [r for r in profiles if (r["candidate_id"], r["parameter"]) in baseline_identities
                and r["api"] == "reference"]
    rows = [r for r in rows if (r["candidate_id"], r["parameter"]) in baseline_identities
            and r["api"] == "reference"]
    if len(profiles) != 589 or len(rows) != 1707:
        raise ValueError("reference comparison coverage differs")
    baseline = output / "ngcc" / architecture
    baseline.mkdir(parents=True, exist_ok=True)
    # Preserve published variance formatting across Python versions when numerically equal.
    if (baseline / "comparison.csv").exists():
        with (baseline / "comparison.csv").open(newline="") as handle:
            previous = {(*profile_identity(r), r["operation"]): r for r in csv.DictReader(handle)}
        for row in rows:
            old = previous.get((*profile_identity(row), row["operation"]), {})
            for field in ("stdev_us", "stdev_cpu_us"):
                if (field in row and old.get(field) and math.isclose(
                        float(old[field]), row[field], rel_tol=1e-14, abs_tol=0)):
                    row[field] = old[field]
    cycles_enabled = architecture in ("aarch64", "rva23")
    if cycles_enabled:
        config_path = Path(__file__).resolve().parents[1] / "benchmarks/overview-frequencies.json"
        value = json.loads(config_path.read_text())[architecture]["frequency_ghz"]
        frequency = Decimal(value) if value is not None else None
        if frequency is not None and (not frequency.is_finite() or frequency <= 0):
            raise ValueError("Invalid estimation frequency for " + architecture)
        for row in rows:
            for metric in ("mean", "median"):
                row[f"{metric}_cycles_estimated"] = estimated_cycles(
                    row.get(f"{metric}_us"), frequency) if row["status"] == "pass" else ""
    write_csv(baseline / "comparison.csv", rows)
    title = {"aarch64": "AArch64", "rva23": "RVA23", "x86_64": "x86_64"}[architecture]
    text = [f"# {title} 参考性能", "",
            f"[完整 CSV](comparison.csv) · [样本与证据](../../data/{architecture}/performance.json) · "
            f"[数据质量](../../data/{architecture}/data-quality.md) · "
            "[候选索引](../../../vendor/CANDIDATES.md)", "",
            "`comparison.csv` 收录 119 个候选、589 个参考参数条目和 1707 行操作统计："
            "580 项有成功采样，5 项按范围排除，4 项官方受限。", "",
            "后端与接口统一为 `Reference_Implementation / reference`。"
            "CSV 保留均值、中位数、P95、样本标准差、最小值、最大值和样本数，耗时单位 µs；"
            "未测量及受限项的耗时为空。", "",
            f"环境：{environment_label(environment)}。实验参数单独标识。", ""]
    english = [f"# {title} reference performance", "",
               f"[Complete CSV](comparison.csv) · [Samples and evidence](../../data/{architecture}/performance.json) · "
               f"[Data quality](../../data/{architecture}/data-quality.md) · "
               "[Candidate index](../../../vendor/CANDIDATES.md)", "",
               "`comparison.csv` contains 119 candidates, 589 reference parameter entries, and 1707 operation rows. "
               "580 entries have successful samples, 5 are excluded by scope, and 4 are officially restricted.", "",
               "Backend and API are consistently `Reference_Implementation / reference`. "
               "The CSV retains mean, median, P95, sample standard deviation, minimum, maximum, "
               "and sample counts, in µs. Unmeasured and restricted entries have blank timings.", "",
               f"Environment: {environment_label(environment, 'en')}. Experimental parameters are marked separately.", ""]
    if cycles_enabled:
        text += [f"CSV 的 cycles 按 µs × 假定 {frequency} GHz × 1000 估算，"
                 "并非硬件计数器实测。频率及依据见[配置](../../overview-frequencies.json)。", ""]
        english += [f"CSV cycles are estimated as µs × an assumed {frequency} GHz × 1000, "
                    "rather than measured with hardware counters. "
                    "See the [configuration](../../overview-frequencies.json) for the frequency basis.", ""]
    text += ["采样方法与限制见[数据质量说明](../../data/" + architecture + "/data-quality.md)。"
             "完整操作统计以 CSV 为入口。", ""]
    english += [f"See [data quality notes](../../data/{architecture}/data-quality.md) "
                "for sampling methods and limitations. The CSV is the complete operation-statistics entry.", ""]
    if (Path(output) / "ngcc/memory" / architecture / "samples.json").is_file():
        text += [f"内存与尺寸：[参考数据](../memory/{architecture}/README.md) · "
                 f"[合并大表](../../ngcc-opt-{architecture}/memory/comparison.csv) · "
                 "[测量说明](../../../docs/zh/memory-collection.md)。", ""]
        english += [f"Memory and sizes: [reference data](../memory/{architecture}/README.md) · "
                    f"[combined table](../../ngcc-opt-{architecture}/memory/comparison.csv) · "
                    "[methods](../../../docs/en/memory-collection.md).", ""]
    write_document_pair(baseline / "README.md", "\n".join(text), "\n".join(english))
    remove_comparison_markdown(baseline)
    return {"candidates": 119, "profiles": len(profiles), "operation_rows": len(rows),
            "samples": sum(r.get("samples", 0) for r in profiles),
            "statuses": dict(collections.Counter(r["status"] for r in profiles)),
            "optimized": {}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    repo = Path(__file__).resolve().parents[1]
    parser.add_argument("--data", type=Path, default=repo / "benchmarks/data/aarch64/performance.json")
    parser.add_argument("--inventory", type=Path, default=repo / "metadata/ngcc/candidates.json")
    parser.add_argument("--output", type=Path, default=repo / "benchmarks")
    a = parser.parse_args()
    print(json.dumps(generate(a.data, a.inventory, a.output), indent=2))


if __name__ == "__main__":
    main()
