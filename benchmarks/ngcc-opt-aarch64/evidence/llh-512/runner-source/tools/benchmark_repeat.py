#!/usr/bin/env python3
"""Repeat four baseline outliers with paired wall/process-CPU operation clocks."""
import argparse
import csv
import datetime
import json
import math
import os
from pathlib import Path
import platform
import statistics
import subprocess
import sys

from benchmark_all import THREAD_KEYS, pause_repairs, resume, run_command, sha, write

CASES = [
    {"id": "sign-26", "module": "sign-26/lib/libSQIsign2D-lvl2.so", "operation": "sign"},
    {"id": "kem-12", "module": "kem-12/lib/libCTL-3329-2048.so", "operation": "keygen"},
    {"id": "sign-18", "module": "sign-18/lib/libOrigami-256.so", "operation": "sign"},
    {"id": "scloudplus-ngcc2026-128-aes", "backend": "scalar", "api": "evp", "operation": "decaps"},
]


def validate(data, case, samples, fixed=False):
    if data.get("schema") != 1 or data.get("validation") != "pass" or data.get("unit") != "ns":
        raise ValueError("unsuccessful or unsupported measurement")
    if data.get("samples") != samples or data.get("cpu_timer") != "CLOCK_PROCESS_CPUTIME_ID":
        raise ValueError("sample count/CPU clock differs")
    wall, cpu = data.get("measurements"), data.get("cpu_measurements")
    if not isinstance(wall, list) or not isinstance(cpu, list) or len(wall) != samples or len(cpu) != samples:
        raise ValueError("missing paired samples")
    if "module" in case:
        if data.get("id") != case["id"] or data.get("scope") != "pqforge-reference-api":
            raise ValueError("reference identity mismatch")
        if len(data.get("public_case_fnv1a64", [])) != samples:
            raise ValueError("missing deterministic-case checksums")
    elif (data.get("algorithm") != case["id"] or data.get("actual_backend") != case["backend"] or
          data.get("scope") != ("evp-fixed-input-decaps" if fixed else "evp-api")):
        raise ValueError("EVP identity mismatch")
    for w, c in zip(wall, cpu):
        if set(w) != set(c) or case["operation"] not in w:
            raise ValueError("operation sets are not paired")
        if not all(isinstance(v, (int, float)) and math.isfinite(v) and v >= 0
                   for row in (w, c) for v in row.values()):
            raise ValueError("invalid timing")
    return data


def describe(data, operation):
    wall = [row[operation] for row in data["measurements"]]
    cpu = [row[operation] for row in data["cpu_measurements"]]
    result = {"samples": len(wall)}
    for name, values in (("wall", wall), ("cpu", cpu)):
        for label, value in (
            ("median", statistics.median(values)), ("mean", statistics.mean(values)),
            ("p95", sorted(values)[math.ceil(len(values) * .95) - 1]),
            ("max", max(values)), ("min", min(values)),
            ("stdev", statistics.stdev(values) if len(values) > 1 else 0)):
            result[label + "_" + name + "_ms"] = value / 1e6
    differences = [w - c for w, c in zip(wall, cpu)]
    result["median_wall_minus_cpu_ms"] = statistics.median(differences) / 1e6
    result["max_wall_minus_cpu_ms"] = max(differences) / 1e6
    peak = wall.index(max(wall))
    result["max_wall_sample_index"] = peak
    result["cpu_at_max_wall_ms"] = cpu[peak] / 1e6
    return result


def export(output, document):
    write(output / "performance.json", document)
    for filename, data in (("performance.csv", document["summary"]), ("statuses.csv", document["statuses"])):
        fields = sorted({key for row in data for key in row})
        with (output / filename).open("w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(data)


def publish(source, output):
    source, output = Path(source), Path(output)
    data = json.loads((source / "performance.json").read_text())
    if data["status"] != "complete" or not data.get("process_recovery", {}).get("restored_at"):
        raise ValueError("repeat collection must complete and restore paused tasks before publication")
    if output.exists():
        raise ValueError("use a fresh publication directory")
    expected = data["protocol"]["batches"] * len(CASES) + 1
    if len(data["records"]) != expected or len({r["key"] for r in data["records"]}) != expected:
        raise ValueError("incomplete or duplicate repeat profiles")
    if (len(data["statuses"]) != expected or not all(row["status"] == "pass" for row in data["statuses"])
            or {row["key"] for row in data["statuses"]} != {row["key"] for row in data["records"]}):
        raise ValueError("repeat status coverage differs")
    summary = {row["key"]: row for row in data["summary"]}
    if len(summary) != expected:
        raise ValueError("repeat summary coverage differs")
    for record in data["records"]:
        raw = source / "raw" / (record["key"] + ".json")
        if sha(raw) != record["raw_sha256"] or json.loads(raw.read_text()) != record["data"]:
            raise ValueError("repeat sample bytes differ")
        case = next(case for case in CASES if case["id"] == record["id"])
        count = data["protocol"]["fixed_decapsulation_control_samples"] if record["fixed_input"] else data["protocol"]["samples_per_batch"]
        validate(record["data"], case, count, record["fixed_input"])
        for field, value in describe(record["data"], case["operation"]).items():
            if not math.isclose(summary[record["key"]][field], value, rel_tol=1e-10, abs_tol=1e-9):
                raise ValueError("repeat statistics differ from paired samples")
    data.pop("process_recovery")
    data["repair_processes_restored"] = True
    output.mkdir(parents=True)
    export(output, data)
    (output / "README.md").write_text(
        "# 异常波动复测\n\n"
        "复测四个项目：SQIsign2D-lvl2 签名、CTL-3329-2048 密钥生成、"
        "Origami-256 签名、Scloud+128 scalar/EVP 解封装。"
        f"每项目 {data['protocol']['batches']} 批，每批 {data['protocol']['samples_per_batch']} 次；"
        f"另有 {data['protocol']['fixed_decapsulation_control_samples']} 次固定输入解封装对照。\n\n"
        "原始操作耗时与进程 CPU 时间成对保存在 `performance.json`；"
        "`performance.csv` 是逐批统计，`statuses.csv` 是流程校验状态。"
        "NGCC 各批使用相同种子序列，并记录公开输出的 FNV-1a64 校验值；"
        "此校验值用于核对重复案例，不作密码学安全用途。"
        "EVP 常规采样每次生成新随机密钥，固定输入对照在同一进程内复用密钥、密文和上下文。\n\n"
        "操作耗时使用 CLOCK_MONOTONIC_RAW，CPU 时间使用 CLOCK_PROCESS_CPUTIME_ID；"
        "CPU 计时间隔包围操作计时间隔，包含两次操作时钟读取。"
        "测量仍为单线程、未硬绑核；其他 PQForge 计算任务在测量期间暂停并已恢复。"
        "跨睡眠运行被丢弃后重试；运行日志、进程记录和失效样本保留在本地缓存。\n",
        encoding="utf-8")
    return {"records": len(data["records"]), "samples": sum(r["data"]["samples"] for r in data["records"]),
            "output": str(output), "checksums": data["deterministic_case_checksums"]}


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "publish":
        parser = argparse.ArgumentParser(description="Publish completed recheck samples")
        parser.add_argument("--source", type=Path, required=True)
        parser.add_argument("--output", type=Path, required=True)
        args = parser.parse_args(sys.argv[2:])
        print(json.dumps(publish(args.source, args.output), indent=2))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("runner", "binary", "package", "provider-path", "build-receipt", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    repo = Path(__file__).resolve().parents[1]
    parser.add_argument("--baseline", type=Path, default=repo / "benchmarks/data/aarch64/performance.json")
    parser.add_argument("--batches", type=int, default=3)
    parser.add_argument("--samples", type=int, default=30)
    parser.add_argument("--fixed-samples", type=int, default=90)
    a = parser.parse_args()
    if platform.system() != "Darwin" or min(a.batches, a.samples, a.fixed_samples) < 1:
        parser.error("macOS and positive batch/sample counts required")
    if a.output.exists():
        parser.error("use a fresh cache output directory")
    a.output.mkdir(parents=True)
    raw = a.output / "raw"
    raw.mkdir()
    baseline = json.loads(a.baseline.read_text())
    build = json.loads(a.build_receipt.read_text())
    module_manifest = json.loads((a.package / "modules.json").read_text())
    module_hashes = {row["path"]: row["sha256"] for row in module_manifest["modules"]}
    originals = {}
    for case in CASES:
        matched = [r for r in baseline["records"] if (r.get("module") == case["module"] if "module" in case else
                   r["id"] == case["id"] and r["api"] == "evp" and r["backend"] == "scalar")]
        if len(matched) != 1:
            parser.error("baseline needs exactly one matching profile")
        originals[case["id"]] = matched[0]
        if "module" in case and (sha(a.package / case["module"]) != module_hashes[case["module"]] or
                               module_hashes[case["module"]] != matched[0]["module_sha256"]):
            parser.error("algorithm module differs from the original baseline")
    if build["source_sha256"]["tools/ngcc_runner.c"] != sha(repo / "tools/ngcc_runner.c"):
        parser.error("measurement source changed after build")
    for name, expected in build["runtime_libraries_sha256"].items():
        if sha(name) != expected:
            parser.error("runtime library changed after build")
    original_libraries = baseline["evidence"]["runtime_libraries_sha256"]
    for name, expected in build["runtime_libraries_sha256"].items():
        basename = Path(name).name
        if basename in original_libraries and expected != original_libraries[basename]:
            parser.error("algorithm/runtime library differs from original collection")
    env = dict(os.environ)
    env.update({name: "1" for name in THREAD_KEYS})
    document = {
        "schema": 1, "status": "running", "baseline_sha256": sha(a.baseline),
        "baseline": str(a.baseline.resolve().relative_to(repo)) if a.baseline.resolve().is_relative_to(repo) else str(a.baseline.resolve()),
        "environment": {**baseline["evidence"]["environment"], "os": platform.platform(),
                        "cpu_timer": "CLOCK_PROCESS_CPUTIME_ID", "cpu_affinity": "not pinned"},
        "protocol": {"batches": a.batches, "samples_per_batch": a.samples,
                     "fixed_decapsulation_control_samples": a.fixed_samples,
                     "reference_inputs": "same sample-index seed schedule in each process; public output FNV-1a64 checksums",
                     "EVP_inputs": "fresh random key per sample; separate one-process fixed key/ciphertext control",
                     "timing": "CPU interval surrounds wall interval; CPU includes the two wall-clock reads",
                     "warmup": "one unmeasured complete flow per process"},
        "fingerprints": {"runner_sha256": sha(a.runner), "binary_sha256": sha(a.binary),
                         "collector_sha256": sha(__file__), "build_receipt_sha256": sha(a.build_receipt),
                         "measurement_source_sha256": build["source_sha256"],
                         "runtime_libraries_sha256": {Path(k).name: v for k, v in build["runtime_libraries_sha256"].items()},
                         "module_manifest_sha256": sha(a.package / "modules.json")},
        "records": [], "summary": [], "statuses": [],
    }
    receipt = a.output / "process-suspension.json"
    guard = idle_guard = None
    jobs = [(case, batch, False) for batch in range(1, a.batches + 1) for case in CASES]
    jobs.append((CASES[-1], 1, True))
    import signal
    def interrupted(sig, frame):
        raise SystemExit(128 + sig)
    for sig in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
        signal.signal(sig, interrupted)
    try:
        idle_guard = subprocess.Popen(["/usr/bin/caffeinate", "-i", "-w", str(os.getpid())])
        guard = pause_repairs(receipt)
        export(a.output, document)
        for case, batch, fixed in jobs:
            samples = a.fixed_samples if fixed else a.samples
            key = f"{case['id']}-batch-{batch}" + ("-fixed-input" if fixed else "")
            result, log = raw / (key + ".json"), raw / (key + ".log")
            print(key, "samples=" + str(samples), flush=True)
            if "module" in case:
                command = [str(a.runner), "speed-cpu", str(a.package / case["module"]), str(samples), str(result), "56"]
            else:
                command = [str(a.binary), "speed", "--algorithm", case["id"], "--backend", "scalar", "--api", "evp",
                           "--provider-path", str(a.provider_path), "--samples", str(samples),
                           "--environment", "single-thread-unpinned-paired-timing", "--cpu-time", "1"]
                if fixed:
                    command += ["--fixed-decaps-input", "1"]
            for attempt in range(3):
                code, threads, observations = run_command(command, log, receipt, env)
                write(raw / (key + ".threads.json"), observations)
                if not any("sleep_seconds" in r for r in observations):
                    break
                for file in (result, log):
                    if file.exists():
                        file.rename(file.with_name(file.name + f".sleep-invalidated-{attempt}"))
            status = {"key": key, "id": case["id"], "batch": batch, "fixed_input": fixed,
                      "exit_code": code, "observed_max_threads": threads or None}
            if code or threads > 1 or any("sleep_seconds" in r for r in observations):
                status["status"] = "failed"
                document["statuses"].append(status)
                export(a.output, document)
                continue
            data = validate(json.loads(result.read_text() if "module" in case else log.read_text()), case, samples, fixed)
            if "module" not in case:
                write(result, data)
            instance = data.get("instance", data.get("algorithm"))
            record = {**status, "status": "pass", "instance": instance, "operation": case["operation"],
                      "module": case.get("module"), "module_sha256": module_hashes.get(case.get("module")),
                      "data": data, "raw_sha256": sha(result)}
            stats = {**status, "instance": instance, "operation": case["operation"], **describe(data, case["operation"])}
            original = next(row for row in baseline["summary"] if row["key"] == originals[case["id"]]["key"]
                            and row["operation"] == case["operation"])
            stats.update(original_median_ms=original["median_us"] / 1000,
                         original_mean_ms=original["mean_us"] / 1000,
                         original_p95_ms=original["p95_us"] / 1000)
            document["records"].append(record)
            document["summary"].append(stats)
            document["statuses"].append({**status, "status": "pass", "samples": samples})
            export(a.output, document)
            print(f"  pass wall median={stats['median_wall_ms']:.3f}ms CPU median={stats['median_cpu_ms']:.3f}ms", flush=True)
        document["deterministic_case_checksums"] = {}
        for case in CASES[:3]:
            records = [r for r in document["records"] if r["id"] == case["id"]]
            document["deterministic_case_checksums"][case["id"]] = (
                len(records) == a.batches and all(r["data"]["public_case_fnv1a64"] ==
                records[0]["data"]["public_case_fnv1a64"] for r in records))
        document["status"] = "complete" if all(s["status"] == "pass" for s in document["statuses"]) else "complete_with_failures"
    except BaseException:
        document["status"] = "interrupted"
        raise
    finally:
        if idle_guard:
            idle_guard.terminate()
            idle_guard.wait(timeout=10)
        if guard:
            resume(receipt)
            guard.wait(timeout=10)
        document["process_recovery"] = json.loads(receipt.read_text()) if receipt.exists() else None
        export(a.output, document)
    print("Repeat collection complete; repair processes restored", flush=True)


if __name__ == "__main__":
    main()
