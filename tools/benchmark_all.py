#!/usr/bin/env python3
"""Serial full-package baselines with checkpoints and repair-job suspension."""
import argparse
import csv
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import signal
import statistics
import subprocess
import sys
import time
from source_snapshot import integrated_source_paths

THREAD_KEYS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
               "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")
REPAIR_TOOLS = ("quiet_command.py", "validate_repair_trial.py", "test_ngcc.py",
                "test_ngcc_kats.py", "complete_ngcc_stage4.py")


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, data):
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    tmp.replace(path)


def processes():
    # Never print command lines: shell ancestors can contain credentials.
    text = subprocess.check_output(
        ["ps", "-axo", "pid=,ppid=,stat=,lstart=,args="], text=True)
    rows = {}
    for line in text.splitlines():
        fields = line.split(None, 8)
        if len(fields) == 9:
            pid, parent = map(int, fields[:2])
            rows[pid] = {"pid": pid, "ppid": parent, "stat": fields[2],
                         "started": " ".join(fields[3:8]), "args": fields[8]}
    return rows


def same_process(row, current):
    return row["pid"] in current and current[row["pid"]]["started"] == row["started"]


def resume(receipt):
    data = json.loads(Path(receipt).read_text())
    if data.get("restored_at"):
        return
    current = processes()
    restored = []
    for row in reversed(data["paused"]):
        if not row["was_stopped"] and same_process(row, current):
            try:
                os.kill(row["pid"], signal.SIGCONT)
                restored.append(row["pid"])
            except ProcessLookupError:
                pass
    data.update(restored_at=now(), resumed_pids=restored)
    write(receipt, data)


def watchdog(parent, receipt):
    identity = processes().get(parent)
    while identity and same_process(identity, processes()):
        if json.loads(Path(receipt).read_text()).get("restored_at"):
            return
        time.sleep(2)
    # A killed supervisor must not leave the benchmark running beside repair jobs.
    data = json.loads(Path(receipt).read_text())
    active = data.get("active_benchmark")
    if active and same_process(active, processes()):
        try:
            os.killpg(active["pid"], signal.SIGKILL)
        except ProcessLookupError:
            pass
    resume(receipt)


def pause_repairs(receipt):
    rows = processes()
    ancestors, pid = set(), os.getpid()
    while pid in rows and pid not in ancestors:
        ancestors.add(pid)
        pid = rows[pid]["ppid"]
    selected = {pid for pid, row in rows.items()
                if pid not in ancestors and "python" in row["args"].lower()
                and "pqforge" in row["args"].lower()
                and any(name in row["args"] for name in REPAIR_TOOLS)}
    # Stop schedulers first, so they cannot resume stopped worker groups.
    selected = sorted(selected, key=lambda p: "quiet_command.py" not in rows[p]["args"])
    data = {"schema": 1, "paused_at": now(), "supervisor_pid": os.getpid(),
            "paused": [], "restored_at": None}
    write(receipt, data)
    guard = subprocess.Popen([sys.executable, str(Path(__file__).resolve()),
                              "--watchdog", str(os.getpid()), str(receipt)],
                             start_new_session=True, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
    stopped = set()
    try:
        while selected:
            for pid in selected:
                if pid in stopped:
                    continue
                row = rows[pid]
                safe = {key: row[key] for key in ("pid", "ppid", "started")}
                safe["was_stopped"] = "T" in row["stat"]
                safe["task"] = next((name for name in REPAIR_TOOLS if name in row["args"]),
                                    Path(row["args"].split()[0]).name)
                # Persist recovery intent before stopping the process.
                data["paused"].append(safe)
                write(receipt, data)
                try:
                    os.kill(pid, signal.SIGSTOP)
                except ProcessLookupError:
                    pass
                stopped.add(pid)
            rows = processes()
            selected = [pid for pid, row in rows.items()
                        if row["ppid"] in stopped and pid not in stopped]
        print(f"Paused {len(stopped)} repair processes; recovery watchdog {guard.pid}", flush=True)
        return guard
    except BaseException:
        resume(receipt)
        raise


def run_command(command, log, receipt, env, bind_cpu=None):
    maximum_threads = 0
    probes = []
    initial_sleep_clock = sleep_clock_ns()
    with log.open("w") as output:
        child = subprocess.Popen(command, stdout=output, stderr=subprocess.STDOUT,
                                 env=env, start_new_session=True, preexec_fn=bind_cpu)
        data = json.loads(receipt.read_text())
        identity = processes().get(child.pid)
        if identity:
            data["active_benchmark"] = {k: identity[k] for k in ("pid", "started")}
        write(receipt, data)
        try:
            while child.poll() is None:
                slept = detected_sleep_seconds(initial_sleep_clock, sleep_clock_ns())
                if slept:
                    probes.append({"at": now(), "sleep_seconds": slept})
                    try:
                        os.killpg(child.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    child.wait()
                    break
                # Observed thread counts; OS scheduling and unrelated user jobs remain uncontrolled.
                probe = subprocess.run(["ps", "-M" if platform.system() == "Darwin" else "-L",
                                        "-p", str(child.pid), "-o", "pid="],
                                       capture_output=True, text=True)
                count = count_thread_rows(probe.stdout, child.pid)
                if probe.returncode == 0 and count:
                    maximum_threads = max(maximum_threads, count)
                    probes.append({"at": now(), "threads": count})
                try:
                    child.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    pass
            slept = detected_sleep_seconds(initial_sleep_clock, sleep_clock_ns())
            if slept and not any("sleep_seconds" in probe for probe in probes):
                probes.append({"at": now(), "sleep_seconds": slept})
            return child.returncode, maximum_threads, probes
        finally:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()
            data = json.loads(receipt.read_text())
            data.pop("active_benchmark", None)
            write(receipt, data)


def count_thread_rows(text, pid):
    # Darwin -M emits its own header despite -o pid=; match data rows by PID.
    return sum(str(pid) in line.split() for line in text.splitlines())


def sleep_clock_ns():
    if not all(hasattr(time, name) for name in ("CLOCK_MONOTONIC_RAW", "CLOCK_UPTIME_RAW")):
        return None
    # Darwin continuous time includes sleep; uptime excludes it.
    return (time.clock_gettime_ns(time.CLOCK_MONOTONIC_RAW)
            - time.clock_gettime_ns(time.CLOCK_UPTIME_RAW))


def detected_sleep_seconds(before, after):
    if before is None or after is None:
        return 0
    return (after - before) / 1e9 if after - before > 500_000_000 else 0


def performance_exclusions(queue):
    return {row["id"]: row.get("exclusion_reason", "excluded by collection policy")
            for row in queue["candidates"] if row.get("performance_collection") is False}


def module_performance_exclusions(queue):
    return {module["path"]: module["reason"] for row in queue["candidates"]
            for module in row.get("performance_excluded_modules", [])}


def exclusion_reason(job, candidates, modules):
    return (candidates.get(job["id"]) or modules.get(job["path"])) if job["kind"] == "ngcc" else None


def resume_document(prior, current, update_reason):
    for key in ("runner_sha256", "binary_sha256", "package_manifest_sha256",
                "build_report_sha256", "source_receipt_sha256", "compile_flags", "source_commit"):
        if prior[key] != current[key]:
            raise ValueError("cannot resume with changed measured inputs: " + key)
    for key in ("collection_scope", "runtime_libraries_sha256"):
        if prior.get(key) != current.get(key):
            if key == "collection_scope" and key not in prior:
                profiles = current[key]["profiles"]
                keys = {r["path"].replace("/", "__") if r["kind"] == "ngcc" else
                        f"{r['id']}__{r['backend']}__{r['api']}" for r in profiles}
                if (prior.get("expected_profiles") == len(keys)
                        and {r["key"] for r in prior["records"]} <= keys):
                    prior[key] = current[key]
                    continue
            raise ValueError("cannot resume with changed measured inputs: " + key)
    old_tool = prior["tool_sha256"]
    if old_tool != current["tool_sha256"]:
        if not update_reason:
            raise ValueError("changed collector requires --collector-update-reason")
        for row in prior["records"]:
            row.setdefault("collector_sha256", old_tool)
        prior.setdefault("collector_updates", []).append({
            "previous_sha256": old_tool, "current_sha256": current["tool_sha256"],
            "reason": update_reason, "at": now(), "existing_records": len(prior["records"])})
        prior["tool_sha256"] = current["tool_sha256"]
    prior["status"] = "running"
    prior.pop("active_profile", None)
    return prior


def summarize(record, identity):
    samples = record["measurements"]
    if not samples or record["samples"] != len(samples):
        raise ValueError("missing or inconsistent samples")
    operations = set(samples[0])
    if not operations or any(set(row) != operations for row in samples):
        raise ValueError("inconsistent operation sets")
    summary = []
    for op in sorted(operations):
        times = [row[op] for row in samples]
        if not all(isinstance(t, (int, float)) and math.isfinite(t) and t >= 0 for t in times):
            raise ValueError("invalid timing")
        median = statistics.median(times) / 1000
        summary.append({**identity, "operation": op, "samples": len(times),
                        "message_bytes": record.get("message_bytes"),
                        "timer": record.get("timer"), "timer_resolution_ns": record.get("timer_resolution_ns"),
                        "zero_duration_samples": times.count(0),
                        "timing_status": "below_clock_resolution" if median == 0 else
                        "contains_zero_duration_samples" if 0 in times else "measured",
                        "median_us": median, "mean_us": statistics.mean(times) / 1000,
                        "p95_us": sorted(times)[math.ceil(len(times) * .95) - 1] / 1000,
                        "stdev_us": statistics.stdev(times) / 1000 if len(times) > 1 else 0,
                        "cycles": None,
                        "throughput_bytes_per_second": record["message_bytes"] * 1e6 / median
                        if record.get("type") == 4 and op == "hash" and median > 0 else None})
    return summary


def export(output, document):
    write(output / "baseline.json", document)
    for name, rows in (("baseline.csv", document["summary"]),
                       ("statuses.csv", document["records"])):
        keys = sorted({k for row in rows for k in row})
        with (output / name).open("w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=keys, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)


def main():
    if len(sys.argv) == 4 and sys.argv[1] == "--watchdog":
        return watchdog(int(sys.argv[2]), Path(sys.argv[3]))
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("runner", "binary", "package", "build-report", "source-receipt", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--provider-path", type=Path)
    parser.add_argument("--policy", type=Path, default=Path(__file__).resolve().parent.parent /
                        "metadata/ngcc/performance-policy.json")
    parser.add_argument("--collector-update-reason",
                        help="Permit an attributed collector policy update; measured binaries and inputs must match")
    a = parser.parse_args()
    a.output = a.output.resolve()
    a.output.mkdir(parents=True, exist_ok=True)
    raw = a.output / "raw"
    raw.mkdir(exist_ok=True)
    manifest = json.loads((a.package / "modules.json").read_text())
    # Use the same scoped module and hash checks as the one-command collector.
    from performance import baseline_jobs, expected_instance
    repository = Path(__file__).resolve().parents[1]
    try:
        checked, _ = baseline_jobs(
            a.package, json.loads((repository / "metadata/ngcc/candidates.json").read_text()),
            json.loads(a.policy.read_text()))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    selected_paths = {job["module"] for job in checked}
    manifest["modules"] = [row for row in manifest["modules"] if row["path"] in selected_paths]
    build = json.loads(a.build_report.read_text())
    if manifest["source_commit"] != build["source_commit"] or platform.machine() != manifest["architecture"]:
        parser.error("package/build/host identity mismatch")
    built = {}
    for row in build["candidates"]:
        if row["build_exit"] != 0:
            parser.error("build report includes failed candidates")
        for path in row["libraries"]:
            built[(row["id"], Path(path).name)] = sha(path)
    for row in manifest["modules"]:
        if sha(a.package / row["path"]) != row["sha256"] or built.get(
                (row["id"], Path(row["path"]).name)) != row["sha256"]:
            parser.error("package hash differs from verified build")
    env = dict(os.environ)
    env.update({key: "1" for key in THREAD_KEYS})
    env["MAKEFLAGS"] = "-j1"
    available = subprocess.check_output([str(a.binary), "list"], text=True, env=env)
    if a.provider_path:
        if not any(a.provider_path.glob("pqforge.*")):
            parser.error("provider path contains no PQForge provider")
    else:
        a.provider_path = next((path for path in (
            a.binary.parent / "ossl-modules", a.binary.parent.parent / "lib/ossl-modules")
            if any(path.glob("pqforge.*"))), None)
    jobs = []
    for line in available.splitlines():
        fields = line.split()
        if len(fields) < 3 or fields[2] != "available=yes":
            continue
        for api in (("native", "evp") if a.provider_path else ("native",)):
            jobs.append({"kind": "integrated", "id": fields[0],
                         "backend": fields[1].removeprefix("backend="), "api": api})
    # All modules are attempted; restricted ones fail through their real API checks.
    modules = sorted(manifest["modules"], key=lambda r: (
        "UVW" in r["path"], "Phoenix" in r["path"],
        {"hash": 0, "kem": 1, "kex": 2, "sign": 3}[r["id"].split("-")[0]], r["path"]))
    jobs.extend({"kind": "ngcc", **row} for row in modules)
    queue = json.loads(a.policy.read_text())
    exclusions = performance_exclusions(queue)
    module_exclusions = module_performance_exclusions(queue)
    preflight = a.output / "plan.json"
    plan = {"schema": 1, "requested_measurement": {"execution_order": "serial", "worker_threads": 1},
            "profiles": [{"id": row["id"], "module": row["path"]} for row in modules]}
    plan.update(performance_run_status="running_single_thread_unpinned_user_approved",
                approved_adjustment={"cpu_affinity": "not pinned", "other_repair_jobs": "paused",
                                     "sampling": "3..30 samples, stop after >=3 and >=15s sampling wall time"},
                result_directory=str(a.output))
    for profile in plan["profiles"]:
        profile["performance_status"] = "pending_single_thread_unpinned"
    plan["requested_measurement"]["timer"] = "CLOCK_MONOTONIC_RAW where available; timer and resolution in raw records"
    write(preflight, plan)
    document = {"schema": 1, "status": "running", "started_at": now(),
                "expected_profiles": len(jobs), "ngcc_modules": len(modules),
                "collection_scope": {"reference_selection": manifest.get("selection"),
                                     "profiles": jobs, "evp": a.provider_path is not None},
                "ngcc_candidates": len({r["id"] for r in modules}),
                "environment": {"cpu": subprocess.check_output(
                    ["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
                    if platform.system() == "Darwin" else platform.processor(),
                    "os": platform.platform(), "architecture": platform.machine(),
                    "worker_threads": 1, "cpu_affinity": "not pinned",
                    "core_isolation": "not asserted", "thread_environment": {k: env[k] for k in THREAD_KEYS},
                    "thread_observation": "ps -M at startup and every 5 seconds; short runs may exit before observation",
                    "timer": "reported by each raw record; raw hardware clock where available", "cycles": None},
                "sleep_protection": "macOS idle sleep assertion; forced lid sleep detected by continuous/uptime clock gap",
                "validation_scope": "API warmup plus per-sample correctness; complete batch KAT gate pending",
                "timing_scope": "API operations; allocation, seeding, loading, validation and checkpoint I/O excluded. "
                                "KEX complete_protocol includes both peers and protocol bookkeeping.",
                "sampling": {"ngcc": "3..30, >=15s sampling wall time after >=3", "integrated": 30,
                             "message_bytes_ngcc": 56, "minimum_for_p95": "reported even for small N; inspect sample count"},
                "source_commit": build["source_commit"],
                "source_receipt_sha256": sha(a.source_receipt), "build_report_sha256": sha(a.build_report),
                "package_manifest_sha256": sha(a.package / "modules.json"),
                "compile_flags": {"c": build["cflags"], "cxx": build["cxxflags"]},
                "runner_compile_flags": "CMake Release: -O3 -DNDEBUG; native architecture",
                "runner_source_sha256": {name: sha(Path(__file__).resolve().parent / name)
                                         for name in ("ngcc_runner.c", "ngcc_main.c", "benchmark_clock.h")},
                "runner_sha256": sha(a.runner), "binary_sha256": sha(a.binary),
                "tool_sha256": sha(__file__),
                "runtime_libraries_sha256": {str(p): sha(p) for directory in
                    (a.binary.parent / "lib", a.binary.parent.parent / "lib", a.provider_path) if directory
                    for p in directory.glob("*") if p.is_file() and p.suffix in (".so", ".dylib")},
                "integration_source_sha256": {str(p.relative_to(Path(__file__).resolve().parents[1])): sha(p)
                    for p in integrated_source_paths(Path(__file__).resolve().parents[1])},
                "measurement_source_sha256": {name: sha(Path(__file__).resolve().parent / name)
                                              for name in ("pqforge.c", "evp_runner.c", "benchmark_clock.h")},
                "records": [], "summary": []}
    if (a.output / "baseline.json").exists():
        prior = json.loads((a.output / "baseline.json").read_text())
        try:
            document = resume_document(prior, document, a.collector_update_reason)
        except ValueError as error:
            parser.error(str(error))
    document["sleep_protection"] = "macOS idle sleep assertion; forced lid sleep detected by continuous/uptime clock gap"
    document.setdefault("runtime_sessions", []).append({
        "started_at": now(), "existing_records": len(document["records"]),
        "sleep_protection": document["sleep_protection"]})
    document["performance_policy"] = {"excluded_candidates": exclusions,
                                      "excluded_modules": module_exclusions,
                                      "policy_sha256": sha(a.policy)}
    document["expected_measured_profiles"] = sum(
        not exclusion_reason(job, exclusions, module_exclusions) for job in jobs)
    # Reclassify clock-limited summaries without rerunning already verified operations.
    for row in document["records"]:
        if row["status"] != "failed" or row.get("exit_code") != 0 or row.get("error") != "invalid timing":
            continue
        result = a.output / row["raw_path"]
        record = json.loads(result.read_text())
        if record.get("validation") != "pass" or record.get("id") != row["id"] or record.get("unit") != "ns":
            raise ValueError("cannot reclassify unverified samples")
        document["summary"].extend(summarize(record, {k: row[k] for k in
            ("key", "id", "instance", "backend", "api", "profile_origin")}))
        row.update(status="pass", samples=record["samples"], raw_sha256=sha(result),
                   summary_recheck="zero durations retained as clock-limited samples",
                   summary_collector_sha256=document["tool_sha256"])
        row.pop("error")
    # Record deliberate exclusions immediately; they are not failed or missing measurements.
    recorded = {r["key"] for r in document["records"]}
    for job in jobs:
        reason = exclusion_reason(job, exclusions, module_exclusions)
        if not reason:
            continue
        key = job["path"].replace("/", "__")
        if key not in recorded:
            document["records"].append({
                "key": key, "id": job["id"], "kind": "ngcc", "module": job["path"],
                "module_sha256": job["sha256"], "status": "excluded",
                "reason": reason, "samples": 0,
                "collector_sha256": document["tool_sha256"]})
    completed = {r["key"] for r in document["records"]}
    receipt = a.output / "process-suspension.json"
    if receipt.exists() and not json.loads(receipt.read_text()).get("restored_at"):
        parser.error("previous supervisor has not restored its processes")
    def interrupted(signum, frame):
        raise SystemExit(128 + signum)
    for sig in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
        signal.signal(sig, interrupted)
    guard = None
    idle_guard = None
    try:
        if platform.system() == "Darwin":
            idle_guard = subprocess.Popen(["/usr/bin/caffeinate", "-i", "-w", str(os.getpid())],
                                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        guard = pause_repairs(receipt)
        export(a.output, document)
        for index, job in enumerate(jobs):
            # Pick up exclusions between parameters without interrupting the current operation.
            digest = sha(a.policy)
            if digest != document["performance_policy"]["policy_sha256"]:
                queue = json.loads(a.policy.read_text())
                exclusions = performance_exclusions(queue)
                module_exclusions = module_performance_exclusions(queue)
                document["performance_policy"] = {
                    "excluded_candidates": exclusions, "excluded_modules": module_exclusions,
                    "policy_sha256": digest}
                document.setdefault("policy_updates", []).append({"at": now(), "sha256": digest})
                document["expected_measured_profiles"] = sum(
                    not exclusion_reason(item, exclusions, module_exclusions) for item in jobs)
            key = (job["path"].replace("/", "__") if job["kind"] == "ngcc" else
                   f"{job['id']}__{job['backend']}__{job['api']}")
            if key in completed:
                continue
            reason = exclusion_reason(job, exclusions, module_exclusions)
            if reason:
                document["records"].append({
                    "key": key, "id": job["id"], "kind": "ngcc", "module": job["path"],
                    "module_sha256": job["sha256"], "status": "excluded", "reason": reason,
                    "samples": 0, "collector_sha256": document["tool_sha256"]})
                completed.add(key)
                export(a.output, document)
                continue
            result = raw / (key + ".samples.json")
            log = raw / (key + ".log")
            # Partial samples from a prior interrupted attempt remain archived.
            if result.exists():
                result.rename(raw / (key + f".interrupted-{time.time_ns()}.json"))
            identity = {"key": key, "id": job["id"], "kind": job["kind"]}
            if job["kind"] == "ngcc":
                identity.update(module=job["path"], module_sha256=job["sha256"],
                                api="reference", profile_origin="experimental" if "PQForge-Wide" in key else "author")
                command = [str(a.runner), "speed", str(a.package / job["path"]), "auto", str(result), "56"]
            else:
                identity.update(backend=job["backend"], api=job["api"], profile_origin="author")
                command = [str(a.binary), "speed", "--algorithm", job["id"], "--backend", job["backend"],
                           "--api", job["api"], "--samples", "30", "--environment", "macos-single-thread-unpinned-repairs-paused"]
                if job["api"] == "evp":
                    command += ["--provider-path", str(a.provider_path)]
            document["active_profile"] = identity
            export(a.output, document)
            print(f"[{index + 1}/{len(jobs)}] {key}", flush=True)
            slept = False
            for attempt in range(1, 4):
                start = time.monotonic()
                code, threads, probes = run_command(command, log, receipt, env)
                write(raw / (key + ".threads.json"), probes)
                sleep_events = [probe for probe in probes if "sleep_seconds" in probe]
                slept = bool(sleep_events)
                if not slept:
                    break
                document.setdefault("sleep_invalidations", []).append({
                    "key": key, "attempt": attempt, "events": sleep_events, "at": now()})
                if attempt < 3:
                    stamp = time.time_ns()
                    for file in (result, log, raw / (key + ".threads.json")):
                        if file.exists():
                            file.rename(file.with_name(file.name + f".sleep-invalidated-{stamp}"))
                    export(a.output, document)
                    print("  sleep interrupted measurement; retrying from warmup", flush=True)
            row = {**identity, "collector_sha256": document["tool_sha256"],
                   "exit_code": code, "elapsed_seconds": time.monotonic() - start,
                   "observed_max_threads": threads or None, "raw_path": str(result.relative_to(a.output)),
                   "log_path": str(log.relative_to(a.output)), "log_sha256": sha(log)}
            row["status"] = "failed"
            if slept:
                row.update(status="interrupted_by_sleep", error="three attempts interrupted by system sleep")
            elif code == 0:
                try:
                    record = json.loads(result.read_text() if job["kind"] == "ngcc" else log.read_text())
                    if record.get("validation") != "pass" or record.get("schema") != 1 or record.get("unit") != "ns":
                        raise ValueError("missing success identity")
                    if job["kind"] == "ngcc":
                        if (record["id"] != job["id"] or record["message_bytes"] != 56
                                or record.get("instance") != expected_instance(job["id"], job["path"])
                                or record.get("actual_backend") != "Reference_Implementation"
                                or record.get("scope") != "pqforge-reference-api"):
                            raise ValueError("NGCC identity mismatch")
                        if not 3 <= record["samples"] <= 30:
                            raise ValueError("NGCC sample count mismatch")
                        row.update(instance=record["instance"], backend=record["actual_backend"])
                    else:
                        if record["algorithm"] != job["id"] or record["actual_backend"] != job["backend"] or record["scope"] != job["api"] + "-api":
                            raise ValueError("integrated identity mismatch")
                        if record["samples"] != 30:
                            raise ValueError("integrated sample count mismatch")
                        write(result, record)
                        row["instance"] = job["id"]
                    if threads > 1:
                        raise ValueError("observed more than one worker thread")
                    document["summary"].extend(summarize(record, {k: row[k] for k in
                        ("key", "id", "instance", "backend", "api", "profile_origin")}))
                    row.update(status="pass", samples=record["samples"], raw_sha256=sha(result))
                except (ValueError, KeyError, OSError) as error:
                    row["error"] = str(error)
            elif job["kind"] == "ngcc" and job["id"] == "sign-19" and "SM3" in key and any(
                    level in key for level in ("384", "512")) and "PQForge-Wide" not in key:
                row["status"] = "restricted"
                row["error"] = "author wide SM3 profile is explicitly unavailable; experimental profiles are separate"
            document["records"].append(row)
            document.pop("active_profile", None)
            export(a.output, document)
            print(f"  {row['status']} N={row.get('samples', 0)} {row['elapsed_seconds']:.2f}s", flush=True)
        document.update(status="complete", finished_at=now())
    except BaseException:
        document.update(status="interrupted", interrupted_at=now())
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
        plan["performance_run_status"] = document["status"] + "_single_thread_unpinned"
        statuses = {r.get("module"): r["status"] for r in document["records"] if r["kind"] == "ngcc"}
        for profile in plan["profiles"]:
            profile["performance_status"] = statuses.get(profile["module"], "pending_single_thread_unpinned")
        write(preflight, plan)
    print("Completed all profiles; repair jobs restored", flush=True)


if __name__ == "__main__":
    main()
