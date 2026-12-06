#!/usr/bin/env python3
"""Collect selected reference/native/EVP profiles or host-specific SIMD comparisons."""
import argparse
import csv
from functools import lru_cache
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
from build_selection import integrated_parameter
from source_snapshot import integrated_source_paths
from generate_performance_comparison import (ARCHITECTURES, SIMD_ARCHITECTURES,
                                             candidate_id, stats)

ROOT = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=1)
def reference_instances():
    path = ROOT / "benchmarks/data/aarch64/performance.json"
    if not path.exists():
        return {}
    return {(row["id"], row["module"]): row["instance"]
            for row in json.loads(path.read_text())["statuses"] if "instance" in row}


def expected_instance(identity, module):
    # Several submissions deliberately report an API instance alias; preserve
    # that frozen mapping rather than assuming filename == API instance.
    return reference_instances().get((identity, module), Path(module).stem.removeprefix("lib"))


def parameter_matches(value, requested):
    return requested is None or requested in (value, Path(value).stem.removeprefix("lib"))


def baseline_jobs(modules, inventory, queue, identity=None, parameter=None, selection=None):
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
    selection = selection if selection is not None else (manifest or {}).get("selection")
    expected = None
    if selection is not None:
        expected = {f"{r['id']}/lib/lib{p}.so" for r in selection["candidates"]
                    if "reference" in r["backends"] for p in r["parameters"]}
        scoped_ids = {r["id"] for r in selection["candidates"] if "reference" in r["backends"]}
        if identity and identity not in scoped_ids:
            raise ValueError("candidate has no reference backend in this selection")
        selected_ids = {identity} if identity else scoped_ids
        expected = {p for p in expected if p.split("/")[0] in selected_ids
                    and parameter_matches(p, parameter)}
        missing_parameters = expected - {r["path"] for r in entries}
        if missing_parameters:
            raise ValueError("missing selected reference modules: " + ", ".join(sorted(missing_parameters)))
    else:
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
        if expected is not None and row["path"] not in expected:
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
    return jobs, {"module_manifest_sha256": sha(manifest_path) if manifest else None,
                  "reference_selection": selection}


def optimized_jobs(listing, architecture, identity=None, parameter=None, api="native",
                   include_scalar_only=False, backend_filter=None):
    architecture = ARCHITECTURES.get(architecture)
    available = set()
    for line in listing.splitlines():
        parts = line.split()
        if len(parts) >= 3 and parts[2] == "available=yes":
            available.add((parts[0], parts[1].removeprefix("backend=")))
    jobs = []
    for algorithm, backend in sorted(available):
        if backend == "scalar":
            if not include_scalar_only:
                continue
        elif backend not in SIMD_ARCHITECTURES:
            continue
        elif SIMD_ARCHITECTURES[backend] != architecture:
            raise ValueError("available SIMD backend does not match this host architecture")
        candidate = candidate_id({"kind": "integrated", "id": algorithm})
        if identity and identity not in (candidate, algorithm):
            continue
        label = algorithm.split("-ngcc2026-", 1)[-1]
        original = integrated_parameter(candidate, label.split("-", 1)[0])
        if not (parameter_matches(label, parameter) or parameter_matches(original, parameter)):
            continue
        backends = (["scalar", backend] if backend != "scalar"
                    and (algorithm, "scalar") in available else [backend])
        for selected_backend in backends:
            if backend_filter and selected_backend != backend_filter:
                continue
            job = {"kind": "integrated", "id": algorithm, "backend": selected_backend, "api": api}
            if job not in jobs:
                jobs.append(job)
    if not jobs:
        raise ValueError("no matching " + ("integrated" if include_scalar_only else "SIMD") +
                         " implementation on this host")
    return jobs


def assembly_jobs(modules, reports, selection, identity=None, parameter=None):
    if platform.machine() == "riscv64":
        from rva23_optimization import BACKEND
    else:
        from arm_optimization import BACKEND
    expected = {f"{r['id']}/lib/lib{p}.so" for r in selection["candidates"]
                if "asm" in r["backends"] and (identity is None or identity == r["id"])
                for p in r["parameters"] if parameter_matches(p, parameter)}
    inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
    jobs, evidence = [], {}
    for report in sorted(reports.glob("*.build.json")):
        data = json.loads(report.read_text())
        rows = [row for row in data.get("modules", []) if row["path"] in expected]
        if not rows:
            continue
        if (data.get("build_exit") != 0 or data.get("backend") != BACKEND
                or ARCHITECTURES.get(data["architecture"]) != ARCHITECTURES.get(platform.machine())
                or data.get("source_commit") != inventory["harness_commit"]):
            raise ValueError("assembly build receipt identity mismatch")
        evidence[str(report)] = sha(report)
        for row in rows:
            path = (modules / row["path"]).resolve(strict=True)
            if not path.is_relative_to(modules.resolve()) or sha(path) != row["sha256"]:
                raise ValueError("assembly module hash or path differs from its build receipt")
            jobs.append({"kind": "ngcc", "id": row["id"], "module": row["path"],
                         "path": str(path), "module_sha256": row["sha256"],
                         "backend": BACKEND, "api": "reference"})
    actual = {job["module"] for job in jobs}
    if expected - actual or len(jobs) != len(actual):
        raise ValueError("missing or duplicate selected assembly modules")
    return jobs, evidence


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
    if job["kind"] == "ngcc" and "module" in job:
        if data.get("instance") != expected_instance(job["id"], job["module"]):
            raise ValueError("sample parameter differs from selected module")
    operations = set(measured[0])
    if not operations or any(set(row) != operations for row in measured):
        raise ValueError("inconsistent operation samples")
    return [{"id": job["id"], "backend": job["backend"], "api": job["api"],
             "parameter": data.get("instance", job["id"]), "operation": op,
             **stats([r[op] for r in measured])} for op in sorted(operations)]


def export(output, document):
    write(output / "performance.json", document)
    for name, rows in (("comparison.csv", document["summary"]), ("statuses.csv", document["statuses"])):
        fields = sorted({key for row in rows for key in row}) or (
            ["id", "backend", "api", "parameter", "operation", "samples", "mean_us"]
            if name == "comparison.csv" else ["id", "backend", "api", "status", "reason"])
        with (output / name).open("w", newline="") as file:
            if fields:
                writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)


def build_file(build, *paths):
    return next((build / path for path in paths if (build / path).exists()), build / paths[0])


def check_integrated_selection(jobs, selection, identity=None, parameter=None, backend=None):
    if selection is None:
        return jobs
    expected = set()
    for row in selection["candidates"]:
        if identity and identity != row["id"]:
            # Algorithm IDs are also accepted by the collector.
            if not any(candidate_id({"kind": "integrated", "id": job["id"]}) == row["id"]
                       and job["id"] == identity for job in jobs):
                continue
        for label in row["parameters"]:
            for level in ("128", "192", "256", "384", "512"):
                if label != integrated_parameter(row["id"], level):
                    continue
                algorithm = (f"scloudplus-ngcc2026-{level}-aes" if row["id"] == "kem-35"
                             else f"mamba-frost-ngcc2026-{level}-aes-apipkc")
                if not (parameter_matches(label, parameter) or
                        parameter_matches(algorithm.split("-ngcc2026-")[1], parameter)):
                    continue
                expected.update((algorithm, b) for b in row["backends"]
                                if b not in ("reference", "asm") and (backend is None or backend == b))
    actual = {(job["id"], job["backend"]) for job in jobs}
    if expected - actual:
        raise ValueError("missing selected integrated implementations: " + str(sorted(expected - actual)))
    return [job for job in jobs if (job["id"], job["backend"]) in expected]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("baseline", "optimized", "selected"))
    parser.add_argument("--id", help="NGCC candidate ID, e.g. kem-35")
    parser.add_argument("--parameter", help="exact module name or integrated parameter, e.g. 128-aes")
    parser.add_argument("--samples", default="30", help="1..10000, or auto for reference modules")
    parser.add_argument("--build-dir", type=Path, default=ROOT / "build")
    parser.add_argument("--modules", type=Path, help="Override reference module package")
    parser.add_argument("--backend", choices=("reference", "scalar", "neon", "avx2", "asm"))
    parser.add_argument("--output", type=Path, help="fresh directory; defaults to a temporary cache directory")
    parser.add_argument("--api", choices=("native", "evp"), default="native")
    parser.add_argument("--provider-path", type=Path)
    parser.add_argument("--message-bytes", type=int, default=56)
    parser.add_argument("--cpu", type=int, help="strict Linux single-CPU binding")
    args = parser.parse_args()
    try:
        if args.samples != "auto" and not 1 <= int(args.samples) <= 10000:
            raise ValueError("samples must be 1..10000")
        if args.samples == "auto" and (args.mode == "optimized" or
                                      (args.mode == "selected" and args.backend != "reference")):
            raise ValueError("auto samples require reference-only collection")
        if not 1 <= args.message_bytes <= 16777216:
            raise ValueError("message size is out of range")
        bind_cpu = prepare_cpu_binding(args.cpu)
        build = args.build_dir.resolve()
        selection_path = build_file(build, "generated/selection.json", "share/pqforge/selection.json")
        selection = json.loads(selection_path.read_text()) if selection_path.exists() else None
        jobs, evidence, binaries = [], {}, {}
        reference = args.mode == "baseline" or (args.mode == "selected" and
                    args.backend in (None, "reference") and (args.modules or selection and any(
                        "reference" in r["backends"] for r in selection["candidates"])))
        integrated = args.mode == "optimized" or (args.mode == "selected" and
                     args.backend not in ("reference", "asm") and (selection is None or any(
                         set(r["backends"]) - {"reference", "asm"} for r in selection["candidates"])))
        if args.mode == "baseline" and args.backend not in (None, "reference"):
            raise ValueError("baseline requires backend reference")
        if args.mode == "optimized" and args.backend == "reference":
            raise ValueError("optimized requires an integrated backend")
        if args.mode == "selected" and args.backend in (None, "asm") and selection is not None:
            if any("asm" in row["backends"] for row in selection["candidates"]):
                binaries["ngcc"] = build_file(build, "pqforge-ngcc", "bin/pqforge-ngcc").resolve(strict=True)
                asm_jobs, asm_evidence = assembly_jobs(
                    build_file(build, "asm-modules", "lib/pqforge/asm-modules"),
                    build_file(build, "assembly-reports", "share/pqforge/assembly"),
                    selection, args.id, args.parameter)
                jobs.extend(asm_jobs)
                evidence["assembly_build_reports_sha256"] = asm_evidence
        if reference:
            if args.mode == "baseline" and (args.api != "native" or args.provider_path):
                raise ValueError("baseline always uses the reference API")
            binaries["ngcc"] = build_file(build, "pqforge-ngcc", "bin/pqforge-ngcc").resolve(strict=True)
            inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
            queue = json.loads((ROOT / "metadata/ngcc/performance-policy.json").read_text())
            modules = (args.modules or build_file(build, "modules", "lib/pqforge/modules",
                                                  str(ROOT / "vendor/ngcc"))).resolve()
            ref_selection = selection if not args.modules and selection_path.exists() else None
            if ref_selection is not None and not (modules / "modules.json").exists():
                raise ValueError("build selected reference modules first; module manifest is missing")
            # Mixed mode filters IDs independently for each API.
            ref_id = args.id
            scoped = ref_selection or (json.loads((modules / "modules.json").read_text()).get("selection")
                                      if (modules / "modules.json").exists() else None)
            if args.mode == "selected" and ref_id and scoped and not any(
                    r["id"] == ref_id and "reference" in r["backends"] for r in scoped["candidates"]):
                reference = False
            if reference:
                try:
                    ref_jobs, ref_evidence = baseline_jobs(modules, inventory, queue, ref_id, args.parameter, ref_selection)
                    jobs.extend(ref_jobs)
                    evidence.update(ref_evidence)
                except ValueError as error:
                    if args.mode != "selected" or not integrated or not str(error).startswith("no matching"):
                        raise
        if integrated:
            binaries["integrated"] = build_file(build, "pqforge", "bin/pqforge").resolve(strict=True)
            listing = subprocess.check_output([str(binaries["integrated"]), "list"], text=True)
            try:
                native_jobs = optimized_jobs(listing, platform.machine(), args.id, args.parameter, args.api,
                                             args.mode == "selected", args.backend)
            except ValueError as error:
                if args.mode != "selected" or not str(error).startswith("no matching"):
                    raise
                native_jobs = []
            if args.mode == "selected":
                native_jobs = check_integrated_selection(native_jobs, selection, args.id,
                                                         args.parameter, args.backend)
            jobs += native_jobs
            if args.provider_path and args.api != "evp":
                raise ValueError("--provider-path requires --api evp")
            if args.api == "evp":
                args.provider_path = (args.provider_path or build_file(
                    build, "ossl-modules", "lib/ossl-modules")).resolve()
                if not any(args.provider_path.glob("pqforge.*")):
                    raise ValueError("build the PQForge provider first")
        if not jobs:
            raise ValueError("no matching implementations in the selected build")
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
    build_report = build / "ngcc-reports/build.json"
    libraries = [p for p in (build / "lib").glob("*") if p.is_file() and p.suffix in (".so", ".dylib")]
    if args.api == "evp" and args.provider_path:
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
                "collection_scope": {"build_selection": selection, "mode": args.mode,
                                     "filters": {"id": args.id, "parameter": args.parameter,
                                                 "backend": args.backend, "api": args.api},
                                     "profiles": [{k: v for k, v in job.items()
                                                   if k not in ("path", "excluded_reason")} for job in jobs]},
                "evidence": {**evidence, "binary_sha256": {k: sha(v) for k, v in binaries.items()},
                             "build_selection_sha256": sha(selection_path) if selection_path.exists() else None,
                             "cmake_cache_sha256": sha(build / "CMakeCache.txt") if (build / "CMakeCache.txt").exists() else None,
                             "reference_build_report_sha256": sha(build_report) if build_report.exists() else None,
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
            if job["kind"] == "ngcc":
                command = [str(binaries["ngcc"]), "speed", job["path"], args.samples, str(result), str(args.message_bytes)]
            else:
                command = [str(binaries["integrated"]), "speed", "--algorithm", job["id"], "--backend", job["backend"],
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
                    data = json.loads(result.read_text() if job["kind"] == "ngcc" else log.read_text())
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
