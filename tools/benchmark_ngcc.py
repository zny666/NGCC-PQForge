#!/usr/bin/env python3
"""Collect native API baselines with explicit CPU binding and validation scope."""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import statistics
import subprocess
import datetime


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare_cpu_binding(cpu):
    if cpu is None:
        return None
    if not hasattr(os, "sched_setaffinity") or not hasattr(os, "sched_getaffinity"):
        raise ValueError("Strict CPU binding is unavailable on this host; affinity hints are not CPU binding")
    if cpu not in os.sched_getaffinity(0):
        raise ValueError("Requested CPU is outside the host's allowed affinity mask")

    def bind():
        os.sched_setaffinity(0, {cpu})
        if os.sched_getaffinity(0) != {cpu}:
            raise RuntimeError("Single-CPU affinity verification failed")

    return bind


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runner", type=Path, required=True)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--queue", type=Path, default=Path(__file__).resolve().parents[1] /
                   "metadata/ngcc/performance-policy.json")
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--source-receipt", type=Path, required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--samples", type=int, default=30)
    p.add_argument("--message-bytes", type=int, default=56)
    p.add_argument("--cpu", type=int, help="Strict Linux CPU binding, verified in the child before exec")
    p.add_argument("--allow-pending-validation", action="store_true",
                   help="Collect native-checked baseline before complete KAT/control validation; record that scope")
    a = p.parse_args()
    if not 1 <= a.samples <= 10000 or not 1 <= a.message_bytes <= 16777216:
        p.error("sample count or message size is out of range")
    try:
        bind_cpu = prepare_cpu_binding(a.cpu)
    except ValueError as error:
        p.error(str(error))
    queue = json.loads(a.queue.read_text())
    gate_state = queue.get("gate", {}).get("state", "tracked_separately")
    if gate_state not in ("ready", "tracked_separately") and not a.allow_pending_validation:
        p.error("complete the recorded repair gate before collecting baselines")
    inventory = json.loads((Path(__file__).resolve().parents[1] /
                            "metadata/ngcc/candidates.json").read_text())
    if a.id not in {r["id"] for r in inventory["candidates"] if r["included"]}:
        p.error("candidate is not in the retained inventory")
    policy = next((r for r in queue["candidates"] if r["id"] == a.id), {})
    if policy.get("performance_collection") is False:
        p.error(policy.get("exclusion_reason", "candidate is excluded from performance collection"))
    package = json.loads((a.package / "modules.json").read_text())
    from performance import baseline_jobs, expected_instance
    try:
        checked, _ = baseline_jobs(a.package, inventory, queue, a.id)
    except (ValueError, OSError) as error:
        p.error(str(error))
    selected_paths = {job["module"] for job in checked}
    native = {"arm64": "arm64", "aarch64": "arm64", "x86_64": "x86_64", "AMD64": "x86_64"}
    if native.get(platform.machine()) != native.get(package["architecture"]):
        p.error("package architecture does not match the native host")
    modules = [r for r in package["modules"] if r["id"] == a.id and r["path"] in selected_paths]
    excluded_paths = {row["path"] for row in policy.get("performance_excluded_modules", [])}
    excluded_modules = [row for row in modules if row["path"] in excluded_paths]
    modules = [row for row in modules if row["path"] not in excluded_paths]
    if not modules:
        p.error("candidate has no native modules in this package")
    build = json.loads(a.build_report.read_text())
    if build["architecture"] != package["architecture"] or build["source_commit"] != package["source_commit"]:
        p.error("build report identity differs from the package")
    built = [r for r in build["candidates"] if r["id"] == a.id and r["build_exit"] == 0]
    if len(built) != 1:
        p.error("candidate needs a successful, unambiguous native build report")
    built_hashes = {Path(path).name: sha(Path(path)) for path in built[0]["libraries"]}
    # Finish integrity checks before executing any candidate operation.
    for row in modules:
        if sha(a.package / row["path"]) != row["sha256"]:
            p.error(f"module hash differs from the package: {row['path']}")
        if built_hashes.get(Path(row["path"]).name) != row["sha256"]:
            p.error(f"module hash differs from the native build: {row['path']}")
    runner = a.runner.resolve(strict=True)
    env = dict(os.environ)
    for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                 "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[name] = "1"
    a.output.mkdir(parents=True, exist_ok=True)
    data, summary = [], []
    for row in modules:
        module = (a.package / row["path"]).resolve()
        result_path = a.output / f"{module.stem}.samples.json"
        log_path = a.output / f"{module.stem}.log"
        # A failed invocation must not leave an older result looking successful.
        if result_path.exists():
            p.error(f"use a fresh output directory: {result_path}")
        with log_path.open("w") as log:
            code = subprocess.run(
                [str(runner), "speed", str(module), str(a.samples),
                 str(result_path), str(a.message_bytes)],
                stdout=log, stderr=subprocess.STDOUT, env=env,
                preexec_fn=bind_cpu).returncode
        if code:
            raise RuntimeError(f"candidate validation failed; inspect {log_path}")
        record = json.loads(result_path.read_text())
        if (record.get("schema") != 1 or record.get("validation") != "pass"
                or record.get("id") != a.id or record.get("unit") != "ns"
                or record.get("scope") != "pqforge-reference-api"
                or record.get("instance") != expected_instance(a.id, row["path"])
                or record.get("actual_backend") != "Reference_Implementation"
                or record.get("samples") != a.samples
                or record.get("message_bytes") != a.message_bytes):
            raise ValueError("benchmark identity or validation mismatch")
        samples = record.get("measurements")
        if not isinstance(samples, list) or len(samples) != a.samples or not samples[0]:
            raise ValueError("missing samples")
        operations = set(samples[0])
        if any(set(sample) != operations for sample in samples):
            raise ValueError("operation sets differ between samples")
        for operation in sorted(operations):
            times = [sample[operation] for sample in samples]
            if not all(isinstance(t, (int, float)) and math.isfinite(t) and t >= 0 for t in times):
                raise ValueError("invalid operation timing")
            median = statistics.median(times) / 1000
            summary.append({
                "id": a.id, "instance": record["instance"],
                "backend": record["actual_backend"], "operation": operation,
                "samples": a.samples, "message_bytes": a.message_bytes,
                "median_us": median, "mean_us": statistics.mean(times) / 1000,
                "zero_duration_samples": times.count(0),
                "timing_status": "below_clock_resolution" if median == 0 else
                "contains_zero_duration_samples" if 0 in times else "measured",
                "p95_us": sorted(times)[math.ceil(a.samples * .95) - 1] / 1000,
                "stdev_us": statistics.stdev(times) / 1000 if a.samples > 1 else 0,
                "cycle": None,
                "throughput_bytes_per_second": a.message_bytes * 1e6 / median
                if record["type"] == 4 and operation == "hash" and median > 0 else None,
            })
        data.append({**record, "module_sha256": row["sha256"], "log_sha256": sha(log_path)})
        print(f"{a.id} {record['instance']}: {a.samples} verified samples", flush=True)
    cpu = platform.processor()
    if platform.system() == "Darwin":
        cpu = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
    document = {
        "schema": 1, "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "environment": {"cpu": cpu, "architecture": platform.machine(),
                        "worker_threads": 1,
                        "cpu_affinity": "single CPU, verified before exec" if bind_cpu else "not pinned",
                        "cpu_id": a.cpu, "core_isolation": "not asserted",
                        "thread_environment": {name: env[name] for name in
                            ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                             "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")},
                        "timer": data[0].get("timer", "CLOCK_MONOTONIC"), "cycles": None},
        "validation_scope": {
            "batch_gate_state": gate_state,
            "pending_validation_explicitly_allowed": a.allow_pending_validation,
            "sample_validation": "native API warmup and per-sample correctness checks",
        },
        "scope": "native PQForge reference API; allocation, loading, seeding and validation excluded; "
                 "complete_protocol includes both peers and protocol bookkeeping",
        "runner_sha256": sha(runner), "package_manifest_sha256": sha(a.package / "modules.json"),
        "runtime_libraries_sha256": {path.name: sha(path) for directory in
                                    (runner.parent / "lib", runner.parent.parent / "lib")
                                    for path in sorted(directory.glob("*"))
                                    if path.is_file() and path.suffix in (".so", ".dylib")},
        "build_report_sha256": sha(a.build_report), "source_receipt_sha256": sha(a.source_receipt),
        "compile_flags": {"c": build["cflags"], "cxx": build["cxxflags"]},
        "source_commit": build["source_commit"],
        "queue_sha256": sha(a.queue), "records": data, "summary": summary,
        "collection_scope": package.get("selection"),
        "excluded_modules": excluded_modules,
    }
    (a.output / "baseline.json").write_text(json.dumps(document, indent=2) + "\n")
    with (a.output / "baseline.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary)


if __name__ == "__main__":
    main()
