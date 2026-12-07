#!/usr/bin/env python3
"""Pair frozen K3 reference modules with RVA23 assembly modules and archive full evidence.

Port of benchmark_arm_optimization.py for the riscv64 measured target. Adds strict
single-CPU binding (--cpu) required by the K3 measurement discipline; baseline
identity is checked against benchmarks/data/rva23/performance.json.
"""
import argparse
import concurrent.futures
import csv
import json
import math
import os
from pathlib import Path
import platform
import shlex
import statistics
import subprocess

from rva23_optimization import BACKEND, ROOT, SOURCE, OPT, host, sha, write
from benchmark_all import THREAD_KEYS
from benchmark_ngcc import prepare_cpu_binding
from build_selection import candidate_workspace
from performance import expected_instance


def validate(data, identity, module, backend, samples, message_bytes, hash_repetitions=1):
    if (data.get("schema") != 1 or data.get("unit") != "ns" or data.get("validation") != "pass"
            or data.get("id") != identity or data.get("instance") != expected_instance(identity, module)
            or data.get("scope") != "pqforge-reference-api" or data.get("actual_backend") != backend
            or data.get("samples") != samples or data.get("message_bytes") != message_bytes):
        raise ValueError("paired measurement identity or validation mismatch")
    if data.get("hash_repetitions", 1) != hash_repetitions:
        raise ValueError("hash repetition policy differs")
    wall, cpu = data.get("measurements"), data.get("cpu_measurements")
    if not isinstance(wall, list) or not wall or not isinstance(cpu, list):
        raise ValueError("missing paired wall/process CPU samples")
    if len(wall) != samples or len(cpu) != samples:
        raise ValueError("paired sample count differs")
    operations = set(wall[0])
    for w, c in zip(wall, cpu):
        if set(w) != operations or set(c) != operations:
            raise ValueError("paired operation set differs")
        if not all(isinstance(v, (int, float)) and math.isfinite(v) and v >= 0
                   for row in (w, c) for v in row.values()):
            raise ValueError("invalid paired timing")
    if len(data.get("public_case_fnv1a64", [])) != samples:
        raise ValueError("missing deterministic case checksums")
    if hash_repetitions > 1:
        if operations != {"hash"}:
            raise ValueError("hash batching requires a hash-only measurement")
        for normalized, raw_key in ((wall, "hash_batch_elapsed_ns"),
                                    (cpu, "hash_batch_cpu_elapsed_ns")):
            elapsed = data.get(raw_key)
            if not isinstance(elapsed, list) or len(elapsed) != samples:
                raise ValueError("missing raw hash batch timings")
            for row, raw in zip(normalized, elapsed):
                if (not isinstance(raw, int) or raw < 0 or
                        not math.isclose(row["hash"], raw / hash_repetitions,
                                         rel_tol=1e-10, abs_tol=1e-8)):
                    raise ValueError("normalized hash timing differs from raw batch")


def compare(reference, optimized, threshold=2.5, target=3.5):
    if reference.get("hash_repetitions", 1) != optimized.get("hash_repetitions", 1):
        raise ValueError("baseline and optimized hash repetition policies differ")
    if set(reference["measurements"][0]) != set(optimized["measurements"][0]):
        raise ValueError("baseline and optimized operations differ")
    if reference["public_case_fnv1a64"] != optimized["public_case_fnv1a64"]:
        raise ValueError("baseline and optimized deterministic public outputs differ")
    operations = set(reference["measurements"][0])
    end_to_end = {"complete_protocol"} if "complete_protocol" in operations else operations
    rows = []
    for operation in [*sorted(operations), "end_to_end"]:
        row = {"operation": operation, "samples": reference["samples"]}
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            base = [sum(r[op] for op in end_to_end) if operation == "end_to_end" else r[operation]
                    for r in reference[key]]
            opt = [sum(r[op] for op in end_to_end) if operation == "end_to_end" else r[operation]
                   for r in optimized[key]]
            b, o = statistics.median(base), statistics.median(opt)
            row.update({f"baseline_{clock}_median_ns": b, f"optimized_{clock}_median_ns": o,
                        f"baseline_{clock}_mean_ns": statistics.mean(base),
                        f"optimized_{clock}_mean_ns": statistics.mean(opt),
                        f"{clock}_speedup": b / o if o > 0 else None})
        speedup = row["wall_speedup"]
        row["performance_status"] = (
            "clock_limited" if speedup is None or row["baseline_wall_median_ns"] == 0 else
            "target" if speedup >= target else "pass" if speedup >= threshold else "below_target")
        rows.append(row)
    return rows


def kat_command(work, identity, label, module, harness, output):
    directory = candidate_workspace(SOURCE, work, identity)
    recipe_log = output / "kat-recipe.log"
    with recipe_log.open("w") as file:
        code = subprocess.run(["make", "-n", f"test-{label}", "NGCC_TESTFLAGS=--timeout 0"],
                              cwd=directory, stdout=file, stderr=subprocess.STDOUT).returncode
    if code:
        raise ValueError("KAT recipe expansion failed")
    lines = [line for line in recipe_log.read_text().splitlines()
             if line.startswith("../bin/ngcc_kat ")]
    if len(lines) != 1:
        raise ValueError("expected one parameter-specific KAT recipe")
    command = shlex.split(lines[0].split(" > ", 1)[0])
    if command[-1] != f"lib/lib{label}.so":
        raise ValueError("KAT recipe parameter differs")
    command[0], command[-1] = str(harness), str(module)
    generated = output / "kat-generated"
    generated.mkdir()
    command[command.index("--out-dir") + 1] = str(generated)
    log = output / "kat.log"
    with log.open("w") as file:
        code = subprocess.run(command, cwd=directory, stdout=file, stderr=subprocess.STDOUT).returncode
    return {"status": "pass" if code == 0 else "failed", "exit_code": code,
            "command": command, "log_sha256": sha(log), "harness_sha256": sha(harness),
            "generated_sha256": {str(path.relative_to(generated)): sha(path)
                                 for path in generated.rglob("*") if path.is_file()}}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runner", type=Path, required=True)
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--optimized", type=Path, required=True)
    p.add_argument("--build-report", type=Path, action="append", required=True)
    p.add_argument("--harness", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--id", action="append")
    p.add_argument("--parameter", action="append")
    p.add_argument("--samples", type=int, default=30)
    p.add_argument("--batches", type=int, default=3)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--message-bytes", type=int, default=56)
    p.add_argument("--hash-repetitions", type=int, default=1,
                   help="Repeat each hash API call within one timed batch; normalize per call")
    p.add_argument("--cpu", type=int, help="strict Linux single-CPU binding for every measurement")
    p.add_argument("--skip-kat", action="store_true", help="Exploratory measurement; never qualifies for archive")
    p.add_argument("--qualify", action="store_true",
                   help="Confirm a coordinated serial run after other optimization tests/builds finish")
    args = p.parse_args()
    if args.output.exists() or args.output.resolve().is_relative_to(ROOT):
        p.error("use a fresh evidence directory outside the repository")
    if args.samples < 3 or args.batches < 1 or args.workers < 1:
        p.error("require at least three samples, one batch and one worker")
    if not 1 <= args.hash_repetitions <= 4096:
        p.error("hash repetitions must be between 1 and 4096")
    if args.qualify and (args.workers != 1 or args.skip_kat):
        p.error("qualification requires serial execution and full KAT")
    bind_cpu = prepare_cpu_binding(args.cpu)
    target = host()
    manifest = json.loads((args.baseline / "modules.json").read_text())
    inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
    if (manifest["source_commit"] != inventory["harness_commit"] or
            manifest["architecture"] != platform.machine()):
        p.error("baseline package pin or architecture differs from this host")
    baseline = {row["path"]: row for row in manifest["modules"]}
    published = {r["module"]: r for r in json.loads(
        (ROOT / "benchmarks/data/rva23/performance.json").read_text())["statuses"]}
    reports = [json.loads(path.read_text()) for path in args.build_report]
    jobs = []
    for report in reports:
        if report["build_exit"] or report["backend"] != BACKEND:
            p.error("assembly build report is not successful")
        if any(sha(ROOT / path) != digest for path, digest in report["inputs_sha256"].items()):
            p.error("optimization source differs from compiled input receipts; rebuild first")
        for row in report["modules"]:
            label = Path(row["path"]).stem.removeprefix("lib")
            if args.id and row["id"] not in args.id or args.parameter and label not in args.parameter:
                continue
            prior = published.get(row["path"], {})
            if prior.get("status") != "pass":
                continue
            reference = baseline.get(row["path"])
            if not reference:
                p.error("baseline package missing the published reference module")
            # Source-anchored baseline identity: the reference is pinned by its frozen
            # source (manifest source_commit == harness_commit above; build_ngcc verifies
            # every reference source file against vendor/ngcc/upstream.json). The binary
            # sha is recorded for audit but is NOT required to match the published binary
            # bit-for-bit: an open-source rebuild from the same frozen source is a valid
            # reference even though its bytes differ across toolchains/environments.
            base_path, opt_path = args.baseline / row["path"], args.optimized / row["path"]
            if sha(base_path) != reference["sha256"] or sha(opt_path) != row["sha256"]:
                p.error("paired module bytes differ from receipts")
            jobs.append({**row, "label": label, "baseline_path": str(base_path),
                         "optimized_path": str(opt_path), "baseline_sha256": reference["sha256"],
                         "published_module_sha256": prior.get("module_sha256"),
                         "baseline_source_rebuilt": reference["sha256"] != prior.get("module_sha256")})
    if not jobs or len({row["path"] for row in jobs}) != len(jobs):
        p.error("need unique matching eligible assembly modules")
    args.output.mkdir(parents=True)
    env = dict(os.environ)
    env.update({key: "1" for key in THREAD_KEYS})
    write(args.output / "plan.json", {"schema": 1, "host": target, "profiles": jobs,
          "workers": args.workers, "samples": args.samples, "batches": args.batches,
          "message_bytes": args.message_bytes,
          "hash_repetitions": args.hash_repetitions,
          "cpu_id": args.cpu,
          "cpu_affinity": "single CPU, verified before exec" if bind_cpu else "not pinned",
          "threshold": 2.5, "target": 3.5,
          "measurement_order": "alternating baseline/optimized by batch",
          "qualification_run": args.qualify,
          "concurrent_load": "coordinated serial confirmation" if args.qualify else
                             "exploratory; other optimization/build jobs may run",
          "runner_sha256": sha(args.runner), "harness_sha256": sha(args.harness),
          "runner": str(args.runner.resolve()), "harness": str(args.harness.resolve()),
          "baseline_manifest": str((args.baseline / "modules.json").resolve()),
          "baseline_manifest_sha256": sha(args.baseline / "modules.json"),
          "build_reports_sha256": {str(path): sha(path) for path in args.build_report}})

    def measure(job):
        folder = args.output / job["id"] / job["label"]
        folder.mkdir(parents=True)
        result = {"id": job["id"], "parameter": job["label"], "module": job["path"],
                  "hash_repetitions": args.hash_repetitions if job["id"].startswith("hash-") else 1,
                  "baseline_sha256": job["baseline_sha256"], "optimized_sha256": job["sha256"],
                  "published_module_sha256": job.get("published_module_sha256"),
                  "baseline_source_rebuilt": job.get("baseline_source_rebuilt", False),
                  "status": "failed", "records": [], "summary": []}
        try:
            if not args.skip_kat:
                result["kat"] = kat_command(folder / "recipe-work", job["id"], job["label"],
                                             Path(job["optimized_path"]), args.harness, folder)
                if result["kat"]["status"] != "pass":
                    raise ValueError("full parameter KAT failed")
            combined = {kind: {"measurements": [], "cpu_measurements": [],
                               "public_case_fnv1a64": [], "samples": 0,
                               "hash_repetitions": args.hash_repetitions if job["id"].startswith("hash-") else 1}
                        for kind in ("baseline", "optimized")}
            for batch in range(args.batches):
                order = ("baseline", "optimized") if batch % 2 == 0 else ("optimized", "baseline")
                data = {}
                for kind in order:
                    raw = folder / f"{kind}-{batch}.json"
                    log = folder / f"{kind}-{batch}.log"
                    command = [str(args.runner), "speed-cpu", job[kind + "_path"], str(args.samples),
                               str(raw), str(args.message_bytes)]
                    repetitions = args.hash_repetitions if job["id"].startswith("hash-") else 1
                    if repetitions > 1:
                        command.append(str(repetitions))
                    with log.open("w") as file:
                        code = subprocess.run(command, stdout=file, stderr=subprocess.STDOUT,
                                              env=env, preexec_fn=bind_cpu).returncode
                    if code:
                        raise ValueError(f"{kind} API correctness failed")
                    data[kind] = json.loads(raw.read_text())
                    validate(data[kind], job["id"], job["path"],
                             "Reference_Implementation" if kind == "baseline" else BACKEND,
                             args.samples, args.message_bytes, repetitions)
                    result["records"].append({"kind": kind, "batch": batch,
                                               "raw": str(raw.relative_to(args.output)),
                                               "sha256": sha(raw), "log_sha256": sha(log)})
                    for key in ("measurements", "cpu_measurements", "public_case_fnv1a64"):
                        combined[kind][key].extend(data[kind][key])
                    combined[kind]["samples"] += args.samples
                compare(data["baseline"], data["optimized"])
            result["summary"] = compare(combined["baseline"], combined["optimized"])
            end_to_end = next(row for row in result["summary"] if row["operation"] == "end_to_end")
            passed = end_to_end["performance_status"] in ("pass", "target")
            result["status"] = end_to_end["performance_status"]
            result["qualified"] = passed and args.qualify
            if not args.qualify:
                result["status"] = "exploratory_" + result["status"]
        except (OSError, ValueError, KeyError, TypeError) as error:
            result["error"] = str(error)
        write(folder / "result.json", result)
        print(f"{job['id']} {job['label']} {result['status']}", flush=True)
        return result

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(measure, jobs))
    document = {"schema": 1, "host": target, "status": "complete",
                "results": results, "qualified": sum(row.get("qualified", False) for row in results)}
    write(args.output / "results.json", document)
    rows = [{**{"id": r["id"], "parameter": r["parameter"], "status": r["status"]}, **s}
            for r in results for s in r["summary"]]
    with (args.output / "comparison.csv").open("w", newline="") as file:
        fields = sorted({key for row in rows for key in row}) or ["id", "parameter", "status", "operation"]
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return 1 if any(row["status"] == "failed" for row in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())