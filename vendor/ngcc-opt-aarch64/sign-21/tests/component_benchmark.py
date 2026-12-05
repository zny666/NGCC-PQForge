#!/usr/bin/env python3
"""Exclusive component timing; output is distinct from end-to-end qualification."""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import statistics
import subprocess

PROFILES = ("ReSolveD-alpha-384f", "ReSolveD-alpha-384s")
OPERATIONS = ("gf384_mul", "gf384_mul64", "gf384_mul128",
              "vole_hash_4096_degree2", "zk_hash_32_1lane",
              "zk_hash_32_2lane", "zk_hash_32_3lane")
THREAD_KEYS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
               "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def execute(argv, log, env):
    with log.open("x") as stream:
        rc = subprocess.run(list(map(str, argv)), env=env, stdout=stream,
                            stderr=subprocess.STDOUT).returncode
    if rc:
        raise RuntimeError(f"exit {rc}: {log}")
    return list(map(str, argv))


def read_raw(path, samples, repetitions):
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    if len(rows) != samples:
        raise ValueError("sample count")
    for row in rows:
        for clock in ("wall", "cpu"):
            total = row[f"{clock}_total_ns"]
            if not isinstance(total, (int, float)) or not math.isfinite(total) or total <= 0:
                raise ValueError("positive finite time required")
            row[f"{clock}_ns"] = total / repetitions
        if not row["output_hex"]:
            raise ValueError("output bytes missing")
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--candidate", type=Path, required=True, help="all-eight build report")
    p.add_argument("--predecessor", type=Path, required=True, help="all-eight build report")
    p.add_argument("--output", type=Path, required=True, help="fresh cache directory")
    p.add_argument("--samples", type=int, default=30)
    p.add_argument("--batches", type=int, default=3)
    args = p.parse_args()
    if os.environ.get("PARENT_EXCLUSIVE_TIMING") != "1":
        raise RuntimeError("parent must confirm all compute is stopped before exclusive timing")
    if args.samples < 2 or args.batches < 2:
        raise ValueError("multiple samples and batches required")
    args.output.mkdir(parents=True, exist_ok=False)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **{k: "1" for k in THREAD_KEYS})
    source = Path(__file__).with_suffix(".c")
    reports, modules = {}, {}
    pins = {str(source): digest(source), str(Path(__file__)): digest(__file__)}
    for side, path in (("candidate", args.candidate), ("predecessor", args.predecessor)):
        report = json.loads(path.read_text())
        if report["id"] != "sign-21" or report["build_exit"] != 0 or report["backend"] != "AArch64_Assembly":
            raise ValueError("actual sign-21 assembly build required")
        reports[side] = {"sha256": digest(path)}
        modules[side] = {}
        for row in report["modules"]:
            if row["parameter"] in PROFILES:
                module = path.parent / "modules" / row["path"]
                if digest(module) != row["sha256"]:
                    raise ValueError("module changed")
                modules[side][row["parameter"]] = {
                    "path": str(module.resolve()), "sha256": row["sha256"]}
        if set(modules[side]) != set(PROFILES):
            raise ValueError("both profiles required")
    raw, summary, commands = [], [], []
    for profile in PROFILES:
        header = args.root / "vendor/ngcc/sign-21/Implementations/Reference_Implementation" / profile
        for path in header.glob("*.h"):
            pins[str(path)] = digest(path)
        binary = args.output / (profile + "-benchmark")
        argv = ["clang", "-O2", "-std=gnu11", "-fno-strict-aliasing",
                "-march=armv8.4-a+crypto+sha3", "-I" + str(header), source, "-o", binary]
        commands.append(execute(argv, args.output / (profile + "-build.log"), env))
        pins[str(binary)] = digest(binary)
        for index, operation in enumerate(OPERATIONS):
            # Calibrate once on predecessor, then use exactly the same repeat
            # count on both sides and all batches. Pilot is not a timing sample.
            pilot = args.output / f"{profile}-{operation}-pilot.jsonl"
            module = modules["predecessor"][profile]["path"]
            commands.append(execute([binary, module, index, 16, 1], pilot, env))
            probe = read_raw(pilot, 1, 16)[0]
            repetitions = max(1, min(1000000, math.ceil(10_000_000 / probe["wall_ns"])))
            paired = {"predecessor": [], "candidate": []}
            for batch in range(args.batches):
                order = ("predecessor", "candidate") if batch % 2 == 0 else ("candidate", "predecessor")
                for side in order:
                    path = args.output / f"{profile}-{operation}-{side}-{batch}.jsonl"
                    commands.append(execute([binary, modules[side][profile]["path"], index,
                                             repetitions, args.samples], path, env))
                    rows = read_raw(path, args.samples, repetitions)
                    paired[side].extend(rows)
                    raw.append({"parameter": profile, "operation": operation, "side": side,
                                "batch": batch, "repetitions": repetitions, "samples": rows})
            outputs = {r["output_hex"] for rows in paired.values() for r in rows}
            if len(outputs) != 1:
                raise ValueError(f"full component output parity failed: {profile} {operation}")
            row = {"candidate_id": "sign-21", "parameter": profile, "operation": operation,
                   "samples": args.samples * args.batches, "repetitions": repetitions}
            for clock in ("wall", "cpu"):
                for side in ("predecessor", "candidate"):
                    values = [r[f"{clock}_ns"] for r in paired[side]]
                    row[f"{side}_{clock}_median_ns"] = statistics.median(values)
                    row[f"{side}_{clock}_mean_ns"] = statistics.mean(values)
                row[f"{clock}_speedup"] = row[f"predecessor_{clock}_median_ns"] / row[f"candidate_{clock}_median_ns"]
            summary.append(row)
            print(profile, operation, f'{row["wall_speedup"]:.3f}x', flush=True)
    for path, expected in pins.items():
        if digest(path) != expected:
            raise ValueError(f"benchmark input changed: {path}")
    for side in modules.values():
        for row in side.values():
            if digest(row["path"]) != row["sha256"]:
                raise ValueError("measured module changed")
    write(args.output / "raw.json", raw)
    write(args.output / "results.json", {
        "status": "pass", "scope": "components", "end_to_end_qualified": False,
        "predecessor_commit": "f3b7bf88178fa536e9cdfbc61247c2c509fb1a9e",
        "samples_per_batch": args.samples, "batches": args.batches,
        "modules": modules, "build_reports": reports, "inputs_sha256": pins,
        "commands": commands, "raw_sha256": digest(args.output / "raw.json"), "results": summary,
        "policy": "parent-confirmed idle; serial single-thread; alternating batch order; no CPU affinity"})
    with (args.output / "comparison.csv").open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)


if __name__ == "__main__":
    main()
