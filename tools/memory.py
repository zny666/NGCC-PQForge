#!/usr/bin/env python3
"""Reference/optimized memory collection. Keep builds, checkpoints and logs in --cache.

Supported hosts: macOS ARM64 (clang, DYLD_INSERT_LIBRARIES zone interposition) and
Linux riscv64 (gcc, LD_PRELOAD symbol interposition). The two heap probes share the
same accounting but not the same allocator, so their byte counts are not directly
comparable across targets.
"""
import argparse
import concurrent.futures
import csv
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
import time


def profile():
    system, machine = platform.system(), platform.machine()
    if system == "Darwin" and machine in ("arm64", "aarch64"):
        return {"target": "aarch64", "cc": "clang", "builder": "arm_optimization",
                "opt_dir": "ngcc-opt-aarch64", "heap_source": "heap_darwin.c",
                "heap_library": "libpqmem.dylib", "stack_asm": "stack_arm64.S",
                "inject": "DYLD_INSERT_LIBRARIES",
                "heap_flags": ["-O2", "-dynamiclib"],
                "version_flag": "--version"}
    if system == "Linux" and machine == "riscv64":
        return {"target": "rva23", "cc": "gcc", "builder": "rva23_optimization",
                "opt_dir": "ngcc-opt-rva23", "heap_source": "heap_linux.c",
                "heap_library": "libpqmem.so", "stack_asm": "stack_riscv.S",
                "inject": "LD_PRELOAD",
                "heap_flags": ["-O2", "-shared", "-fPIC"],
                "version_flag": "--version"}
    raise SystemExit("Probes support macOS ARM64 and Linux riscv64 only")


def canon(name):
    """Module metadata and the timing CSVs spell some parameters differently.
    sign-19's -PQForge-Wide-v1 modules are the timing CSV's （实验） entries; the
    plain names are the officially restricted ones, so the marker must survive."""
    name = name.replace("-PQForge-Wide-v1", "（实验）").replace("（实验）", "exp")
    s = re.sub(r"[^a-z0-9]", "", name.lower())
    for marker, plain in (("bikev2", "bike"), ("wchainv1", "wchain"), ("wchainv2", "wchain")):
        s = s.replace(marker, plain)
    return s[:-3] if s.endswith("ref") else s


def timeout_plan(args):
    """Budget the runner's whole validated flow, including the extra signature verify."""
    inputs = {"reference": args.timing_reference, "optimized": args.timing_optimized}
    timings = {k: list(csv.DictReader(v.open())) for k, v in inputs.items()}
    configs = [r for r in csv.DictReader(args.statuses.open()) if r["status"] == "timeout"]
    weights = {"kem": {"keygen": 1, "encaps": 1, "decaps": 1},
               "sign": {"keygen": 1, "sign": 1, "verify": 2},
               "hash": {"hash": 2}}
    rows = []
    for config in configs:
        kind, cid, parameter = (config[k] for k in ("implementation", "candidate_id", "parameter"))
        aliases = {parameter}
        if cid == "kem-05":
            aliases.add(parameter.replace("BIKE_v2_", "BIKE_"))
        if cid == "sign-33":
            aliases.add(parameter.lower())
            aliases.add(parameter.lower().replace("-", "_"))
        selected = [r for r in timings[kind] if r["candidate_id"] == cid
                    and r["parameter"] in aliases and r.get("status", "pass") == "pass"]
        if not selected:
            keys = {canon(parameter)}
            stem = Path(config.get("module", "")).stem
            if stem:
                keys.add(canon(stem[3:] if stem.startswith("lib") else stem))
            selected = [r for r in timings[kind] if r["candidate_id"] == cid
                        and canon(r["parameter"]) in keys and r.get("status", "pass") == "pass"]
        if not selected:
            raise ValueError(f"No matching timing for {kind}/{cid}/{parameter}")
        by_op = {r["operation"]: r for r in selected}
        if config["type"] == "kex":
            ops = {op: 1 for op in by_op if op.startswith(("init_", "pass_", "derive_"))}
            if not all(op in ops for op in ("init_a", "init_b", "derive_a", "derive_b")):
                raise ValueError("Incomplete KEX operation timing")
        else:
            ops = weights[config["type"]]
        total = 0.0
        components = []
        for op, count in ops.items():
            r = by_op[op]
            field = next((f for f in ("max_us", "p95_us", "mean_us") if r.get(f)), None)
            if not field:
                raise ValueError(f"No usable time for {parameter}/{op}")
            value = float(r[field]) / 1e6
            if not math.isfinite(value) or value < 0:
                raise ValueError("Invalid timing value")
            total += count * value
            components.append({"operation": op, "calls": count, "seconds": value,
                               "statistic": field, "samples": int(r["samples"])})
        native = max(60, math.ceil((3 * total + 30) / 30) * 30)
        row = {"implementation": kind, "candidate_id": cid, "parameter": parameter,
               "module": config["module"], "timing_parameter": selected[0]["parameter"],
               "flow_sum_operation_max_seconds": round(total, 6),
               "timeouts_seconds": {"native": native, "heap": 2 * native,
                                    "stack": math.ceil((1.25 * native + 15) / 30) * 30},
               "components": components}
        rows.append(row)
    plan = {"schema": 1, "policy": "native=max(60,ceil30(3*sum(operation max * calls)+30)); "
            "heap=2*native; stack=ceil30(1.25*native+15)",
            "signature_validation": "One normal verify and one modified-message verify",
            "timing_inputs_sha256": {k: sha(v) for k, v in inputs.items()},
            "configurations": rows}
    atomic(args.plan_output, plan)
    with args.plan_output.with_suffix(".csv").open("w", newline="") as f:
        flat = [{k: v for k, v in r.items() if k not in ("components", "timeouts_seconds")} |
                {mode + "_timeout_seconds": limit for mode, limit in r["timeouts_seconds"].items()}
                for r in rows]
        fields = list(flat[0]) if flat else [
            "implementation", "candidate_id", "parameter", "module", "timing_parameter",
            "flow_sum_operation_max_seconds", "native_timeout_seconds",
            "heap_timeout_seconds", "stack_timeout_seconds"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(flat)
    print(json.dumps(plan, indent=2))


def read_timeout_plan(path):
    doc = json.loads(path.read_text())
    if doc.get("schema") != 1:
        raise ValueError("Unsupported timeout plan schema")
    result = {}
    for row in doc["configurations"]:
        key = row["implementation"], row["module"]
        if key in result or key[0] not in ("reference", "optimized"):
            raise ValueError("Duplicate or invalid timeout plan configuration")
        limits = row["timeouts_seconds"]
        if set(limits) != {"native", "heap", "stack"} or any(
                not isinstance(v, int) or v < 1 for v in limits.values()):
            raise ValueError("Timeouts must be positive integer seconds for all three modes")
        result[key] = limits
    return result


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    tmp.replace(path)


def environment():
    env = dict(os.environ)
    for key in ("DYLD_INSERT_LIBRARIES", "LD_PRELOAD"):
        env.pop(key, None)
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
              "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[k] = "1"
    return env


def run_logged(command, cache, name):
    result = subprocess.run([str(x) for x in command], cwd=cache,
                            capture_output=True, text=True, env=environment())
    (cache / (name + ".stdout")).write_text(result.stdout)
    (cache / (name + ".stderr")).write_text(result.stderr)
    if result.returncode:
        raise RuntimeError(f"{name} exited {result.returncode}; see {cache / (name + '.stderr')}")
    return result.stdout


def workers(value):
    v = int(value)
    if not 1 <= v <= 4:
        raise argparse.ArgumentTypeError("workers must be between 1 and 4")
    return v


def positive(value):
    v = int(value)
    if v < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return v


def build(args):
    repo, cache = args.repo, args.cache
    prof = args.profile
    if not args.skip_reference:
        run_logged([sys.executable, repo / "tools/build_ngcc.py", "--source",
                    repo / "vendor/ngcc", "--output", cache / "reference-reports",
                    "--workers", args.workers, "--jobs", "1", "--module-output",
                    cache / "reference-modules"], cache, "build-reference")
    sys.path.insert(0, str(repo / "tools"))
    builder = importlib.import_module(prof["builder"])
    def optimized(path):
        cid = path.parent.name
        # Use official builder; keep build concurrency distinct from collection.
        receipt = builder.build(cid, None, cache / "optimized-work" / cid,
                                cache / "optimized-reports", 1, cache / "optimized-modules")
        return {"id": cid, "modules": len(receipt["modules"]), "status": "pass"}
    if not args.skip_optimized:
        paths = sorted((repo / "vendor" / prof["opt_dir"]).glob("*/implementation.json"))
        if not paths:
            raise ValueError("No optimized implementation manifests")
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            receipts = list(pool.map(optimized, paths))
        atomic(cache / "optimized-build-statuses.json", receipts)
    if not args.skip_core:
        cmake = ["cmake", "-S", repo, "-B", args.build_dir,
                 "-DCMAKE_BUILD_TYPE=Release", "-DPQFORGE_CANDIDATES=", "-DPQFORGE_PROVIDER=OFF"]
        if args.openssl_root:
            cmake.append("-DOPENSSL_ROOT_DIR=" + str(args.openssl_root))
        run_logged(cmake, cache, "configure-core")
        run_logged(["cmake", "--build", args.build_dir, "--parallel", "2"], cache, "build-core")
    probes = Path(__file__).resolve().parent / "memory"
    lib = args.build_dir / "lib"
    cc = prof["cc"]
    run_logged([cc] + prof["heap_flags"] + [probes / prof["heap_source"],
                "-o", cache / prof["heap_library"]], cache, "build-heap")
    run_logged([cc, "-O2", "-I" + str(repo / "include"), probes / "runner.c",
                probes / prof["stack_asm"], "-L" + str(lib), "-lpqforge",
                "-Wl,-rpath," + str(lib), "-o", cache / "memory_runner"], cache, "build-runner")
    run_logged([cc, "-O2", probes / "rss_calibration.c", "-o",
                cache / "rss_calibration"], cache, "build-rss-calibration")
    atomic(cache / "probe-build.json", {"runner_sha256": sha(cache / "memory_runner"),
           "heap_sha256": sha(cache / prof["heap_library"]),
           "probe_source_sha256": {p.name: sha(p) for p in sorted(probes.iterdir()) if p.is_file()}})


def parse_record(stdout):
    lines = [l for l in stdout.splitlines() if l.startswith('{"schema":1,')]
    return json.loads(lines[-1]) if lines else None


def validate_sample(data, module, mode, case):
    if not data or data.get("validation") != "pass" or data.get("result") != 0:
        raise ValueError("Runner validation failed")
    if data["mode"] != mode or data["sample"] != case or data["id"] != module.parts[-3]:
        raise ValueError("Runner identity mismatch")
    if any(o.get("result") or o.get("tracker_overflow") for o in data["operations"]):
        raise ValueError("Operation failure or heap tracker overflow")


def collect_one(args, kind, module, slot=0):
    relative = "/".join(module.parts[-3:])
    name = kind + "__" + relative.replace("/", "__")
    checkpoint = args.cache / "profiles" / (name + ".json")
    limits = getattr(args, "timeout_overrides", {}).get(
        (kind, relative), {mode: args.timeout for mode in ("native", "heap", "stack")})
    if args.timeout_scale != 1:
        limits = {m: max(1, math.ceil(v * args.timeout_scale)) for m, v in limits.items()}
    identity = {"implementation": kind, "module": relative, "module_sha256": sha(module),
                "runner_sha256": sha(args.runner), "heap_sha256": sha(args.heap_library),
                "cases": args.cases, "timeout": limits}
    result = {"identity": identity, "backend_kind": kind, "module": relative,
              "module_sha256": identity["module_sha256"], "requested_samples": args.cases,
              "samples": [], "status": "in_progress"}
    if checkpoint.exists():
        old = json.loads(checkpoint.read_text())
        old_identity = old.get("identity", {})
        if {k: v for k, v in old_identity.items() if k != "timeout"} != {
                k: v for k, v in identity.items() if k != "timeout"}:
            raise ValueError(f"Cache identity changed for {relative}; use a new --cache")
        if old_identity.get("timeout") != limits:
            old.setdefault("budget_history", []).append(old_identity.get("timeout"))
            old["identity"] = identity
            atomic(checkpoint, old)
        result = old
    seen = {}
    for s in result["samples"]:
        key = (s["mode"], s["sample"])
        validate_sample(s, module, *key)
        if key in seen:
            raise ValueError("Duplicate cached profile")
        seen[key] = s
    expected = {(mode, case) for case in range(args.cases) for mode in ("native", "heap", "stack")}
    if not seen.keys() <= expected:
        raise ValueError("Unexpected cached profile")
    for case in range(args.cases):
        peers = [s for s in result["samples"] if s["sample"] == case]
        if len({s["public_checksum"] for s in peers}) > 1:
            raise ValueError("Cached cross-mode output mismatch")
    if len({(s["parameter"], s["backend"]) for s in result["samples"]}) > 1:
        raise ValueError("Cached configuration identity mismatch")
    if result["status"] == "pass":
        if seen.keys() != expected:
            raise ValueError("Incomplete cached pass")
        return result
    if result["status"] not in ("in_progress", "pass") and not args.retry_failed:
        return result
    result.pop("failure", None)
    result["status"] = "in_progress"
    atomic(checkpoint, result)
    for case in range(args.cases):
        for mode in ("native", "heap", "stack"):
            if (mode, case) in seen:
                continue
            env = environment()
            if mode == "heap":
                env[args.profile["inject"]] = str(args.heap_library)
            command = [str(args.runner), str(module), mode, str(case)]
            if args.cores:
                command = ["taskset", "-c", str(args.cores[slot % len(args.cores)])] + command
            prefix = args.cache / "logs" / f"{name}.{case}.{mode}"
            try:
                started = time.monotonic()
                run = subprocess.run(command, cwd=args.cache, env=env, timeout=limits[mode],
                                     capture_output=True, text=True)
                prefix.with_suffix(prefix.suffix + ".stdout").write_text(run.stdout)
                prefix.with_suffix(prefix.suffix + ".stderr").write_text(run.stderr)
                data = parse_record(run.stdout)
                if run.returncode:
                    raise ValueError(f"Runner exited {run.returncode}")
                validate_sample(data, module, mode, case)
                data["elapsed_seconds"] = time.monotonic() - started
                peers = [s for s in result["samples"] if s["sample"] == case]
                if any(s["public_checksum"] != data["public_checksum"] for s in peers):
                    raise ValueError("Cross-mode output mismatch")
                if peers and any(s["parameter"] != data["parameter"] or
                                 s["backend"] != data["backend"] for s in peers):
                    raise ValueError("Cross-mode identity mismatch")
                if any(s["parameter"] != data["parameter"] or s["backend"] != data["backend"]
                       for s in result["samples"]):
                    raise ValueError("Configuration identity mismatch")
                result["samples"].append(data)
                atomic(checkpoint, result)
            except subprocess.TimeoutExpired as e:
                for suffix, text in ((".stdout", e.stdout), (".stderr", e.stderr)):
                    prefix.with_suffix(prefix.suffix + suffix).write_text(
                        text.decode(errors="replace") if isinstance(text, bytes) else text or "")
                result.update(status="timeout", failure={"mode": mode, "sample": case,
                                                        "limit_seconds": limits[mode]})
            except ValueError as e:
                result.update(status="measurement_failed", failure={"mode": mode, "sample": case,
                                                                    "reason": str(e)})
            if result["status"] != "in_progress":
                atomic(checkpoint, result)
                return result
    result["status"] = "pass"
    atomic(checkpoint, result)
    return result


def collect(args):
    excluded, eligible = set(), None
    exclusion_rows = []
    if args.scope_file:
        scope = json.loads(args.scope_file.read_text())
        if isinstance(scope, dict):
            eligible = {r["module"] for r in scope.get("statuses", []) if r["status"] == "pass"}
            exclusion_rows = [{"module": r["module"], "status": r["status"],
                               "reason": r.get("reason", "Outside provided runtime scope")}
                              for r in scope.get("statuses", []) if r["status"] != "pass"]
        else:
            excluded = {r["module"] for r in scope if r["status"] in ("excluded", "restricted")}
            exclusion_rows = scope
    tasks = []
    for kind, directory in (("reference", args.reference_modules),
                            ("optimized", args.optimized_modules)):
        paths = sorted(directory.glob("*/lib/*.so"))
        if not paths:
            raise ValueError(f"No modules under {directory}")
        for path in paths:
            rel = "/".join(path.parts[-3:])
            if args.only_plan and (kind, rel) not in args.timeout_overrides:
                continue
            if rel not in excluded and (eligible is None or rel in eligible):
                tasks.append((kind, path))
    if args.only_plan and set(tasks_key for tasks_key in (
            (kind, "/".join(path.parts[-3:])) for kind, path in tasks)) != set(args.timeout_overrides):
        raise ValueError("Timeout plan contains missing or scope-excluded modules")
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda item: collect_one(args, item[0], item[1], item[2]),
                                [(kind, path, i) for i, (kind, path) in enumerate(tasks)]))
    atomic(args.cache / "raw-measurements.json", results)
    atomic(args.cache / "excluded-and-restricted.json", exclusion_rows)
    revision = subprocess.run(["git", "-C", str(args.repo), "rev-parse", "HEAD"],
                              capture_output=True, text=True)
    compiler = subprocess.run([args.profile["cc"], args.profile["version_flag"]],
                              capture_output=True, text=True)
    flags = "See build receipts and logs; not inferred by collector"
    report = args.cache / "reference-reports" / "build.json"
    if report.exists():
        flags = json.loads(report.read_text()).get("cflags", flags)
    env = {
        "commit": args.commit or (revision.stdout.strip() if revision.returncode == 0 else "unknown"),
        "host": platform.platform(), "cpu": platform.machine(),
        "compiler": compiler.stdout.splitlines()[0] if compiler.returncode == 0 else "unknown",
        "workers": args.workers, "samples": args.cases, "message_bytes": 56,
        "timeout_seconds": args.timeout, "native_rss_scope": "fresh process entire validated flow",
        "measurement_binary_sha256": sha(args.runner),
        "heap_probe_binary_sha256": sha(args.heap_library),
        "reference_build_flags": flags,
        "measurement_compile_flags": "See probe-build.json / build-runner logs"}
    if args.cores:
        env["pinned_cores"] = args.cores
        env["timeout_scale"] = args.timeout_scale
        env["parallelism_note"] = ("Memory collection is not a timing measurement; child processes "
                                   "are pinned one per core. Wall-clock limits are scaled by "
                                   "--timeout-scale so contention cannot cause spurious timeouts.")
    if args.profile["target"] == "rva23":
        env["heap_probe_method"] = "LD_PRELOAD symbol interposition of the glibc allocator"
        env["allocator"] = "glibc malloc"
        env["cross_target_comparability"] = (
            "aarch64 figures were collected on macOS with the Apple zone allocator; "
            "rva23 figures use Linux/glibc. Absolute bytes are not comparable across targets.")
        for path, key in (("/proc/cpuinfo", "cpuinfo"), ("/sys/devices/system/cpu/cpu0/isa", "isa")):
            p = Path(path)
            if p.exists():
                text = p.read_text(errors="replace")
                env[key] = text.strip()[:4096] if key == "isa" else "\n".join(
                    sorted({l.strip() for l in text.splitlines()
                            if l.startswith(("isa", "mmu", "uarch", "mvendorid", "marchid", "mimpid"))}))
    notes = args.cache / "reference-build-notes.json"
    if notes.exists():
        env["reference_build_notes"] = json.loads(notes.read_text())
    notes = args.cache / "collection-notes.json"
    if notes.exists():
        env["collection_notes"] = json.loads(notes.read_text())
    probes = args.cache / "probe-build.json"
    if probes.exists():
        env["probe_source_sha256"] = json.loads(probes.read_text()).get("probe_source_sha256", {})
    atomic(args.cache / "environment.json", env)
    if args.timeout_plan:
        atomic(args.cache / "timeout-plan.json", json.loads(args.timeout_plan.read_text()))
    print(json.dumps({"configurations": len(results),
                      "pass": sum(r["status"] == "pass" for r in results)}))


def sizes(args):
    rows = []
    for kind, directory in (("reference", args.reference_modules),
                            ("optimized", args.optimized_modules)):
        text = run_logged([args.build_dir / "pqforge-ngcc", "list", directory],
                          args.cache, kind + "-declared-sizes")
        info = 0
        for line in text.splitlines():
            if not line.startswith("INFO "):
                continue
            m = re.fullmatch(r"INFO (\S+) (.*?) type=(\d+) variant=(\S+) (.*)", line)
            if not m:
                raise ValueError("Unexpected metadata output: " + line)
            cid, parameter, typ, backend, tail = m.groups()
            fields = dict(re.findall(r"(\w+)=([^\s]+)", tail))
            row = {"candidate_id": cid, "parameter": parameter, "implementation": kind,
                   "backend": backend, "type": int(typ),
                   "module": "/".join(Path(fields["module"]).parts[-3:]),
                   "scope": "declared API sizes; signature and KEX keys are capacity/maxima"}
            for src, dst in (("pk", "pk_capacity_bytes"), ("sk", "sk_capacity_bytes"),
                             ("ct", "ct_capacity_bytes"), ("ss", "ss_capacity_bytes"),
                             ("sig", "signature_capacity_bytes"), ("digest", "digest_bytes"),
                             ("passes", "kex_passes")):
                row[dst] = int(fields[src])
            rows.append(row)
            info += 1
        if info != len(list(directory.glob("*/lib/*.so"))):
            raise ValueError(f"Metadata coverage mismatch for {kind}; see logs")
    with (args.cache / "declared-sizes.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Declared sizes: {len(rows)} modules")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("build", "collect", "sizes", "calibrate", "plan"))
    p.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "pqforge-memory")
    p.add_argument("--build-dir", type=Path)
    p.add_argument("--reference-modules", type=Path)
    p.add_argument("--optimized-modules", type=Path)
    p.add_argument("--runner", type=Path)
    p.add_argument("--heap-library", type=Path)
    p.add_argument("--workers", type=workers, default=4)
    p.add_argument("--cases", type=positive, default=3)
    p.add_argument("--timeout", type=positive, default=35)
    p.add_argument("--timeout-plan", type=Path)
    p.add_argument("--only-plan", action="store_true", help="Collect only configurations in the timeout plan")
    p.add_argument("--timing-reference", type=Path)
    p.add_argument("--timing-optimized", type=Path)
    p.add_argument("--statuses", type=Path)
    p.add_argument("--plan-output", type=Path)
    p.add_argument("--scope-file", type=Path)
    p.add_argument("--retry-failed", action="store_true")
    p.add_argument("--openssl-root", type=Path)
    p.add_argument("--cores", help="Comma-separated CPU list; one child process per core, round robin")
    p.add_argument("--timeout-scale", type=float, default=1.0,
                   help="Multiply every wall-clock limit; use >= parallelism when sharing cores")
    p.add_argument("--commit", help="Record this revision when the working copy has no .git")
    p.add_argument("--skip-reference", action="store_true")
    p.add_argument("--skip-optimized", action="store_true")
    p.add_argument("--skip-core", action="store_true")
    args = p.parse_args()
    if args.action == "plan":
        if not all((args.timing_reference, args.timing_optimized, args.statuses, args.plan_output)):
            p.error("plan requires timing-reference, timing-optimized, statuses and plan-output")
        timeout_plan(args)
        return
    if args.only_plan and not args.timeout_plan:
        p.error("--only-plan requires --timeout-plan")
    args.timeout_overrides = read_timeout_plan(args.timeout_plan) if args.timeout_plan else {}
    if args.timeout_scale < 1:
        p.error("--timeout-scale must be >= 1")
    args.profile = profile()
    args.cores = [c.strip() for c in args.cores.split(",") if c.strip()] if args.cores else []
    args.repo, args.cache = args.repo.resolve(), args.cache.resolve()
    for key, default in (("build_dir", "core-build"), ("reference_modules", "reference-modules"),
                         ("optimized_modules", "optimized-modules"), ("runner", "memory_runner"),
                         ("heap_library", args.profile["heap_library"])):
        setattr(args, key, (getattr(args, key) or args.cache / default).resolve())
    args.cache.mkdir(parents=True, exist_ok=True)
    (args.cache / "logs").mkdir(exist_ok=True)
    if args.action == "calibrate":
        for mode in ("native", "heap", "stack"):
            env = environment()
            if mode == "heap":
                env[args.profile["inject"]] = str(args.heap_library)
            command = [str(args.runner), "calibrate", mode, "0"]
            if args.cores:
                command = ["taskset", "-c", args.cores[0]] + command
            r = subprocess.run(command, cwd=args.cache, env=env, capture_output=True,
                               text=True, timeout=math.ceil(args.timeout * args.timeout_scale))
            (args.cache / ("calibrate-" + mode + ".stdout")).write_text(r.stdout)
            (args.cache / ("calibrate-" + mode + ".stderr")).write_text(r.stderr)
            data = parse_record(r.stdout)
            if r.returncode or not data or data["validation"] != "pass":
                raise RuntimeError("Calibration failed; see logs")
            atomic(args.cache / ("calibrate-" + mode + ".json"), data)
        run_logged([args.cache / "rss_calibration"], args.cache, "calibrate-rss")
    else:
        {"build": build, "collect": collect, "sizes": sizes}[args.action](args)


if __name__ == "__main__":
    main()
