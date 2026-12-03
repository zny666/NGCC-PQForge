#!/usr/bin/env python3
"""Differential hash API tests and all frozen, parameter-specific KAT files."""
import argparse
import concurrent.futures
import ctypes
import hashlib
import json
from pathlib import Path
import random
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from benchmark_arm_optimization import kat_command
from arm_optimization import sha


def differential(identity, label, baseline, optimized, output):
    digest_bits = (768 if label == "Garnet_768" else
                   1024 if "1024" in label and "Cap" not in label else
                   768 if label == "Pavelor-768" else 512)
    size = digest_bits // 8
    libraries = [ctypes.CDLL(str(path)) for path in (baseline, optimized)]
    functions = [library.CryptHash for library in libraries]
    for function in functions:
        function.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_ulonglong, ctypes.c_void_p]
        function.restype = ctypes.c_int
    rng = random.Random(0x41455335)
    boundaries = [64, 80, 96, 112, 128, 192, 256, 512, 1024, 2048, 8192, 65536]
    lengths = sorted(set(range(2049)) | {n * 8 + delta for n in boundaries
                                       for delta in range(-9, 10)})
    records = []
    for index, bits in enumerate(lengths):
        data = rng.randbytes((bits + 7) // 8)
        offset = index % 16 + 1
        source = ctypes.create_string_buffer(b"\xa5" * offset + data + b"\x5a" * 16)
        source_before = source.raw
        outputs = []
        returns = []
        for function in functions:
            result = ctypes.create_string_buffer(b"\xc3" * (offset + size + 16))
            rc = function(digest_bits, ctypes.byref(source, offset), bits,
                          ctypes.byref(result, offset))
            if source.raw != source_before:
                raise AssertionError(f"{label}/{bits}: modified input")
            if result.raw[:offset] != b"\xc3" * offset or result.raw[offset + size:-1] != b"\xc3" * 16:
                raise AssertionError(f"{label}/{bits}: output guard corruption")
            outputs.append(result.raw[offset:offset + size])
            returns.append(rc)
        if returns != [0, 0] or outputs[0] != outputs[1]:
            raise AssertionError(f"{label}/{bits}: differential mismatch {returns}")
        records.append({"bits": bits, "offset": offset, "input": data.hex(),
                        "baseline": outputs[0].hex(), "optimized": outputs[1].hex()})
    receipt = {"schema": 1, "id": identity, "parameter": label, "status": "pass",
               "seed": 0x41455335, "tests": len(records), "baseline_sha256": sha(baseline),
               "optimized_sha256": sha(optimized), "cases": records}
    output.write_text(json.dumps(receipt) + "\n")
    return len(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", action="append", choices=["hash-35", "hash-22", "hash-11"])
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--optimized", type=Path, required=True)
    parser.add_argument("--harness", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--differential-only", action="store_true")
    args = parser.parse_args()
    if args.output.exists() or args.output.resolve().is_relative_to(Path("/Users/bytedance/dev")):
        parser.error("use a fresh cache evidence directory outside /Users/bytedance/dev")
    args.output.mkdir(parents=True)
    jobs = []
    for identity in args.id or ["hash-35", "hash-22", "hash-11"]:
        config = json.loads((ROOT / "vendor/ngcc-opt-aarch64" / identity / "implementation.json").read_text())
        for label in config["parameters"]:
            jobs.append((identity, label))

    def validate(job):
        identity, label = job
        folder = args.output / identity / label
        folder.mkdir(parents=True)
        relative = Path(identity) / "lib" / f"lib{label}.so"
        baseline, optimized = args.baseline / relative, args.optimized / relative
        count = differential(identity, label, baseline, optimized, folder / "differential.json")
        result = {"id": identity, "parameter": label, "differential_tests": count,
                  "status": "pass", "differential_sha256": sha(folder / "differential.json")}
        if not args.differential_only:
            recipe = kat_command(folder / "recipe-work", identity, label, optimized, args.harness, folder)
            if recipe["status"] != "pass":
                raise AssertionError(f"{label}: standard KAT failed")
            command = recipe["command"]
            ledger = ROOT / "vendor/ngcc" / identity / "kat.sha256"
            rows = [line.split() for line in ledger.read_text().splitlines()
                    if line.split()[-1].startswith(label + "/")]
            full = any("KAT_2_33_" in row[-1] or "KAT_Loop_" in row[-1] for row in rows)
            if full:
                command.insert(1, "--full")
                with (folder / "kat-full.log").open("w") as log:
                    rc = subprocess.run(command, cwd=folder / "recipe-work" / identity,
                                        stdout=log, stderr=subprocess.STDOUT).returncode
                if rc:
                    raise AssertionError(f"{label}: full KAT failed, exit {rc}")
            generated = folder / "kat-generated"
            result["frozen_kat"] = []
            for expected, mode, relative_name in rows:
                file = generated / Path(relative_name).name
                canonical = b"".join(line.rstrip(b"\r \t") + b"\n"
                                     for line in file.read_bytes().split(b"\n")
                                     if line.rstrip(b"\r \t"))
                if mode != "strict" or hashlib.sha256(canonical).hexdigest() != expected:
                    raise AssertionError(f"{label}: frozen KAT mismatch {relative_name}")
                result["frozen_kat"].append({"path": relative_name,
                                            "canonical_sha256": expected, "raw_sha256": sha(file)})
            result["kat"] = recipe
            result["full_command"] = command if full else None
            result["coverage"] = "all frozen files; absent long/loop vectors are not claimed"
        (folder / "result.json").write_text(json.dumps(result, indent=2) + "\n")
        print(f"{identity}/{label}: {count} differential cases, "
              f"{len(result.get('frozen_kat', []))} frozen KAT files PASS", flush=True)
        return result

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(validate, jobs))
    (args.output / "results.json").write_text(json.dumps({
        "schema": 1, "status": "pass", "results": results,
        "differential_tests": sum(row["differential_tests"] for row in results),
        "frozen_kat_files": sum(len(row.get("frozen_kat", [])) for row in results),
        "harness_sha256": sha(args.harness),
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
