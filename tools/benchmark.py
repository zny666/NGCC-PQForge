#!/usr/bin/env python3
"""Collect available implementations; preserve raw samples and source hashes."""
import argparse
import csv
import datetime
import hashlib
import json
import math
import pathlib
import statistics
import subprocess


def run(*args):
    return subprocess.check_output(args, text=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", required=True, type=pathlib.Path)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    parser.add_argument("--environment", required=True)
    parser.add_argument("--samples", type=int, default=30)
    args = parser.parse_args()
    if not 1 <= args.samples <= 100000:
        parser.error("samples must be 1..100000")
    binary = args.binary.resolve(strict=True)
    root = pathlib.Path(__file__).resolve().parent.parent
    sources = [root / "CMakeLists.txt"]
    for directory in ("src", "include", "tests", "tools", "cmake", "examples"):
        sources.extend(p for p in (root / directory).rglob("*") if p.is_file()
                       and p.suffix in {".c", ".h", ".py", ".txt", ".in"})
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(sources)}
    fingerprint = hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()
    records, summary = [], []
    for line in run(str(binary), "list").splitlines():
        parts = line.split()
        if len(parts) < 3 or parts[2] != "available=yes":
            continue
        algorithm, backend = parts[0], parts[1].removeprefix("backend=")
        data = json.loads(run(str(binary), "speed", "--algorithm", algorithm,
                              "--backend", backend, "--samples", str(args.samples),
                              "--environment", args.environment))
        if (data.get("schema") != 1 or data.get("validation") != "pass"
                or data.get("algorithm") != algorithm or data.get("actual_backend") != backend
                or data.get("unit") != "ns" or data.get("samples") != args.samples):
            raise ValueError("benchmark identity or validation mismatch")
        measurements = data.get("measurements")
        if not isinstance(measurements, list) or len(measurements) != args.samples:
            raise ValueError("sample count mismatch")
        for operation in ("keygen", "encaps", "decaps"):
            times = [sample.get(operation) for sample in measurements]
            if not all(isinstance(v, (int, float)) and math.isfinite(v) and v > 0 for v in times):
                raise ValueError("missing or invalid timing")
            ordered = sorted(times)
            summary.append({"algorithm": algorithm, "backend": backend, "operation": operation,
                            "samples": len(times), "mean_us": statistics.mean(times) / 1000,
                            "median_us": statistics.median(times) / 1000,
                            "p95_us": ordered[math.ceil(len(times) * 0.95) - 1] / 1000,
                            "stdev_us": statistics.stdev(times) / 1000 if len(times) > 1 else 0})
        records.append(data)
        print(f"Collected {algorithm} {backend}: {args.samples} verified samples", flush=True)
    if not records:
        raise ValueError("no available implementations")
    document = {"schema": 1, "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "base_git_commit": run("git", "-C", str(root), "rev-parse", "HEAD").strip(),
                "source_fingerprint_sha256": fingerprint, "source_files_sha256": hashes,
                "binary_sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
                "records": records, "summary": summary}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, indent=2) + "\n")
    csv_path = args.output.with_suffix(".csv")
    with csv_path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)
    print(f"Saved {args.output} and {csv_path}", flush=True)


if __name__ == "__main__":
    main()
