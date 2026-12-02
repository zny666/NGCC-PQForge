#!/usr/bin/env python3
"""Run reference baselines or host-specific SIMD comparisons with one command."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import signal
import subprocess
import tempfile

from benchmark_all import (THREAD_KEYS, pause_repairs, resume, run_command, sha, write,
                           performance_exclusions, module_performance_exclusions)
from benchmark_ngcc import prepare_cpu_binding
from source_snapshot import integrated_source_paths
from generate_performance_comparison import (ARCHITECTURES, SIMD_ARCHITECTURES,
                                             candidate_id, stats)

ROOT = Path(__file__).resolve().parents[1]


def parameter_matches(value, requested):
    return requested is None or requested in (value, Path(value).stem.removeprefix("lib"))


def baseline_jobs(modules, inventory, queue, identity=None, parameter=None):
    manifest_path = modules / "modules.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else None
    if manifest:
        host = ARCHITECTURES.get(platform.machine())
        if host is None or ARCHITECTURES.get(manifest["architecture"]) != host:
            raise ValueError("module package architecture does not match this host")
        if manifest["source_commit"] != inventory["harness_commit"]:
            raise ValueError("module package source pin differs from the inventory")
        entries = manifest["modules"]
    else:
        entries = [{"id": path.parts[0], "path": str(path)}
                   for path in sorted(p.relative_to(modules) for p in modules.glob("*/lib/*"))
                   if path.suffix in (".so", ".dylib")]
    included = {r["id"] for r in inventory["candidates"] if r["included"]}
    if identity and identity not in included:
        raise ValueError("unknown candidate ID")
    selected_ids = {identity} if identity else included
    exclusions, excluded_modules = performance_exclusions(queue), module_performance_exclusions(queue)
    if identity in exclusions:
        raise ValueError(exclusions[identity])
    present = {r["id"] for r in entries}
    missing = selected_ids - present - set(exclusions)
    if missing:
        raise ValueError("build reference modules first; missing candidates: " + ", ".join(sorted(missing)))
    jobs = []
    for row in entries:
        if row["id"] not in selected_ids or not parameter_matches(row["path"], parameter):
            continue
        path = (modules / row["path"]).resolve(strict=True)
        if not path.is_relative_to(modules.resolve()):
            raise ValueError("module path escapes the package")
        digest = sha(path)
        if manifest and digest != row["sha256"]:
            raise ValueError("module hash differs from the package: " + row["path"])
        reason = exclusions.get(row["id"]) or excluded_modules.get(row["path"])
        jobs.append({"kind": "ngcc", "id": row["id"], "module": row["path"],
                     "path": str(path), "module_sha256": digest,
                     "backend": "Reference_Implementation", "api": "reference",
                     "excluded_reason": reason})
    if not jobs:
        raise ValueError("no matching reference parameter; use a module name such as Aigis-enc1")
    if len({r["path"] for r in jobs}) != len(jobs):
        raise ValueError("duplicate reference modules")
    return jobs, {"module_manifest_sha256": sha(manifest_path) if manifest else None}


def optimized_jobs(listing, architecture, identity=None, parameter=None, api="native"):
    architecture = ARCHITECTURES.get(architecture)
    available = set()
    for line in listing.splitlines():
        parts = line.split()
        if len(parts) >= 3 and parts[2] == "available=yes":
            available.add((parts[0], parts[1].removeprefix("backend=")))
    jobs = []
    for algorithm, backend in sorted(available):
        if backend not in SIMD_ARCHITECTURES:
            continue
        if SIMD_ARCHITECTURES[backend] != architecture:
            raise ValueError("available SIMD backend does not match this host architecture")
        candidate = candidate_id({"kind": "integrated", "id": algorithm})
        if identity and identity not in (candidate, algorithm):
            continue
        label = algorithm.split("-ngcc2026-", 1)[-1]
        if not parameter_matches(label, parameter):
            continue
        if (algorithm, "scalar") not in available:
            raise ValueError("SIMD implementation has no scalar control")
        for selected_backend in ("scalar", backend):
            job = {"kind": "integrated", "id": algorithm, "backend": selected_backend, "api": api}
            if job not in jobs:
                jobs.append(job)
    if not jobs:
        raise ValueError("no matching SIMD implementation on this host")
    return jobs


def validate_samples(data, job, samples, message_bytes):
    if (data.get("schema") != 1 or data.get("unit") != "ns"
            or data.get("validation") != "pass" or data.get("actual_backend") != job["backend"]):
        raise ValueError("sample validation or actual backend mismatch")
    scope = "pqforge-reference-api" if job["kind"] == "ngcc" else job["api"] + "-api"
    if data.get("scope") != scope or data.get("id", data.get("algorithm")) != job["id"]:
        raise ValueError("sample identity or API mismatch")
    measured = data.get("measurements")
    count = data.get("samples")
    if (not isinstance(measured, list) or not measured or len(measured) != count
            or (samples != "auto" and count != int(samples))
            or (samples == "auto" and not 3 <= count <= 30)):
        raise ValueError("sample count mismatch")
    if job["kind"] == "ngcc" and data.get("message_bytes") != message_bytes:
        raise ValueError("message size mismatch")
    operations = set(measured[0])
    if not operations or any(set(row) != operations for row in measured):
        raise ValueError("inconsistent operation samples")
    return [{"id": job["id"], "backend": job["backend"], "api": job["api"],
             "parameter": data.get("instance", job["id"]), "operation": op,
             **stats([r[op] for r in measured])} for op in sorted(operations)]


def export(output, document):
    write(output / "performance.json", document)
    for name, rows in (("comparison.csv", document["summary"]), ("statuses.csv", document["statuses"])):
        fields = sorted({key for row in rows for key in row})
        with (output / name).open("w", newline="") as file:
            if fields:
                writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("baseline", "optimized"))
    parser.add_argument("--id", help="NGCC candidate ID, e.g. kem-35")
    parser.add_argument("--parameter", help="exact module name or integrated parameter, e.g. 128-aes")
    parser.add_argument("--samples", default="30", help="1..10000, or auto for reference modules")
    parser.add_argument("--build-dir", type=Path, default=ROOT / "build")
    parser.add_argument("--modules", type=Path, default=ROOT / "vendor/ngcc")
    parser.add_argument("--output", type=Path, help="fresh directory; defaults to a temporary cache directory")
    parser.add_argument("--api", choices=("native", "evp"), default="native")
    parser.add_argument("--provider-path", type=Path)
    parser.add_argument("--message-bytes", type=int, default=56)
    parser.add_argument("--cpu", type=int, help="strict Linux single-CPU binding")
    args = parser.parse_args()
    try:
        if args.samples != "auto" and not 1 <= int(args.samples) <= 10000:
            raise ValueError("samples must be 1..10000")
        if args.samples == "auto" and args.mode != "baseline":
            raise ValueError("auto samples are supported only for baseline")
        if not 1 <= args.message_bytes <= 16777216:
            raise ValueError("message size is out of range")
        bind_cpu = prepare_cpu_binding(args.cpu)
        build = args.build_dir.resolve()
        if args.mode == "baseline":
            if args.api != "native" or args.provider_path:
                raise ValueError("baseline always uses the reference API")
            binary = (build / "pqforge-ngcc").resolve(strict=True)
            inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
            queue = json.loads((ROOT / "metadata/ngcc/optimization-queue.json").read_text())
            jobs, evidence = baseline_jobs(args.modules.resolve(), inventory, queue, args.id, args.parameter)
        else:
            binary = (build / "pqforge").resolve(strict=True)
            listing = subprocess.check_output([str(binary), "list"], text=True)
            jobs = optimized_jobs(listing, platform.machine(), args.id, args.parameter, args.api)
            evidence = {}
            if args.provider_path and args.api != "evp":
                raise ValueError("--provider-path requires --api evp")
            if args.api == "evp":
                args.provider_path = (args.provider_path or build / "ossl-modules").resolve(strict=True)
                if not any(args.provider_path.glob("pqforge.*")):
                    raise ValueError("build the PQForge provider first")
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    architecture = ARCHITECTURES.get(platform.machine(), platform.machine())
    if args.output:
        output = args.output.resolve()
        if output.exists():
            parser.error("use a fresh output directory")
        output.mkdir(parents=True)
    else:
        output = Path(tempfile.mkdtemp(prefix=f"pqforge-{args.mode}-{architecture}-"))
    print(f"Output: {output}", flush=True)
    raw = output / "raw"
    raw.mkdir()
    env = dict(os.environ)
    env.update({name: "1" for name in THREAD_KEYS})
    libraries = [p for p in (build / "lib").glob("*") if p.is_file() and p.suffix in (".so", ".dylib")]
    if args.api == "evp":
        libraries += list(args.provider_path.glob("pqforge.*"))
    source_paths = [ROOT / "CMakeLists.txt", *integrated_source_paths(ROOT)]
    for directory in ("src", "include", "tools"):
        source_paths += [p for p in (ROOT / directory).rglob("*")
                         if p.is_file() and p.suffix in (".c", ".h", ".py")]
    document = {"schema": 1, "mode": args.mode, "status": "running",
                "environment": {"architecture": architecture, "os": platform.platform(),
                                "worker_threads": 1, "cpu_id": args.cpu,
                                "cpu_affinity": "single CPU, verified before exec" if bind_cpu else "not pinned",
                                "thread_environment": {name: env[name] for name in THREAD_KEYS}},
                "validation_scope": "API warmup and per-sample correctness; complete KAT tracked separately",
                "evidence": {**evidence, "binary_sha256": sha(binary),
                             "runtime_libraries_sha256": {str(p): sha(p) for p in libraries},
                             "source_files_sha256": {str(p.relative_to(ROOT)): sha(p) for p in source_paths}},
                "records": [], "summary": [], "statuses": []}
    receipt = output / "process-suspension.json"
    guard = idle_guard = None

    def interrupted(sig, frame):
        raise SystemExit(128 + sig)

    for sig in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
        signal.signal(sig, interrupted)
    try:
        if platform.system() == "Darwin":
            idle_guard = subprocess.Popen(["/usr/bin/caffeinate", "-i", "-w", str(os.getpid())])
        guard = pause_repairs(receipt)
        export(output, document)
        for index, job in enumerate(jobs):
            identity = {k: v for k, v in job.items() if k not in ("path", "excluded_reason")}
            if job.get("excluded_reason"):
                document["statuses"].append({**identity, "status": "excluded", "reason": job["excluded_reason"]})
                export(output, document)
                continue
            result, log = raw / f"{index}.json", raw / f"{index}.log"
            if args.mode == "baseline":
                command = [str(binary), "speed", job["path"], args.samples, str(result), str(args.message_bytes)]
            else:
                command = [str(binary), "speed", "--algorithm", job["id"], "--backend", job["backend"],
                           "--samples", args.samples, "--api", args.api,
                           "--environment", args.mode + "-" + architecture]
                if args.api == "evp":
                    command += ["--provider-path", str(args.provider_path)]
            for attempt in range(3):
                code, threads, observations = run_command(command, log, receipt, env, bind_cpu)
                if not any("sleep_seconds" in row for row in observations):
                    break
                for path in (log, result):
                    if path.exists():
                        path.rename(path.with_name(path.name + f".sleep-invalidated-{attempt}"))
            status = {**identity, "exit_code": code, "observed_max_threads": threads or None}
            write(raw / f"{index}.observations.json", observations)
            if code or threads > 1 or any("sleep_seconds" in row for row in observations):
                status["status"] = "failed"
                status["log"] = str(log)
            else:
                try:
                    data = json.loads(result.read_text() if args.mode == "baseline" else log.read_text())
                    summary = validate_samples(data, job, args.samples, args.message_bytes)
                    status.update(status="pass", samples=data["samples"])
                    digest = hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
                    document["records"].append({**identity, "data": data, "data_sha256": digest})
                    document["summary"].extend(summary)
                except (ValueError, OSError, KeyError, TypeError) as error:
                    status.update(status="failed", reason=str(error), log=str(log))
            document["statuses"].append(status)
            export(output, document)
            print(f"{index+1}/{len(jobs)} {job['id']} {job.get('module', job['backend'])} {status['status']}", flush=True)
        document["status"] = "complete_with_failures" if any(r["status"] == "failed" for r in document["statuses"]) else "complete"
    except BaseException:
        document["status"] = "interrupted"
        raise
    finally:
        if idle_guard:
            idle_guard.terminate()
            idle_guard.wait(timeout=10)
        if receipt.exists():
            resume(receipt)
        if guard:
            guard.wait(timeout=10)
        document["process_recovery"] = json.loads(receipt.read_text()) if receipt.exists() else None
        export(output, document)
    print(f"Saved {output / 'comparison.csv'} and {output / 'performance.json'}", flush=True)
    return 1 if document["status"] != "complete" else 0


if __name__ == "__main__":
    raise SystemExit(main())
