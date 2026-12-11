#!/usr/bin/env python3
"""Emit repo-format comparison.csv rows from a qualify run's raw samples.

Statistics follow tools/benchmark_all.py: mean/median/stdev over pooled batches,
p95 = sorted[ceil(N*0.95)-1].  For KEMs and KEXs, end_to_end is the per-sample sum of the
protocol operations, matching the harness' complete-flow definition.
"""
import csv
import glob
import json
import math
import pathlib
import statistics
import sys
from decimal import Decimal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from estimated_cycles import estimated_cycles

ROOT = pathlib.Path(__file__).resolve().parents[1]
ALG = {"hash-06": "Cuishen", "kem-12": "CTL", "hash-19": "MoFang", "hash-09": "Eijen", "hash-14": "Laurus", "hash-15": "Litchi", "hash-12": "Iphe", "hash-30": "ZC-DM", "hash-31": "ZC-DMC", "hash-32": "ZC-EDMC", "kem-27": "NTRE", "kem-41": "ZEN", "kem-28": "OAEP-NTRU", "kem-02": "Amoeba", "kem-09": "CheetahKEM", "kem-21": "MAMBA-Viper", "kem-40": "YuanYang.KEM", "sign-02": "BiT", "sign-34": "YuanYang.DSA", "kem-14": "DTRU", "kem-06": "BRA", "kem-07": "BRQC", "kem-37": "TriQ-KEM", "kem-16": "HARE", "kem-23": "Mito", "kex-06": "MAMBA-NIKE", "hash-20": "Mozi", "sign-15": "lwrdsa", "kem-19": "Lore", "kex-03": "CreTAKE", "hash-33": "Thunder", "hash-18": "MEGASCON", "sign-13": "GreatWall", "sign-09": "DOVE", "sign-19": "Phoenix-SM3", "sign-21": "ReSolveD-alpha", "sign-11": "FlexTree", "hash-11": "Garnet", "kem-11": "COMPASS-KEM", "sign-33": "VDOO", "kex-07": "NEV-AKE", "kex-04": "DKEX", "sign-05": "Chinith", "kem-38": "UVW Key Encapsulation Mechanism", "sign-14": "Lynxer", "sign-29": "Tins"}
CAT = {"hash-06": "hash", "kem-12": "kem", "hash-19": "hash", "hash-09": "hash", "hash-14": "hash", "hash-15": "hash", "hash-12": "hash", "hash-30": "hash", "hash-31": "hash", "hash-32": "hash", "kem-27": "kem", "kem-41": "kem", "kem-28": "kem", "kem-02": "kem", "kem-09": "kem", "kem-21": "kem", "kem-40": "kem", "sign-02": "sign", "sign-34": "sign", "kem-14": "kem", "kem-06": "kem", "kem-07": "kem", "kem-37": "kem", "kem-16": "kem", "kem-23": "kem", "kex-06": "kex", "hash-20": "hash", "sign-15": "sign", "kem-19": "kem", "kex-03": "kex", "hash-33": "hash", "hash-18": "hash", "sign-13": "sign", "sign-09": "sign", "sign-19": "sign", "sign-21": "sign", "sign-11": "sign", "hash-11": "hash", "kem-11": "kem", "sign-33": "sign", "kex-07": "kex", "kex-04": "kex", "sign-05": "sign", "kem-38": "kem", "sign-14": "sign", "sign-29": "sign"}


def rows_for(run_dir, cid):
    out = []
    for f in sorted(glob.glob(f"{run_dir}/{cid}/*/result.json")):
        d = json.load(open(f))
        base = f.rsplit("/", 1)[0]
        per = {}
        for rf in sorted(glob.glob(base + "/optimized-*.json")):
            r = json.load(open(rf))
            for row in r["measurements"]:
                for op, v in row.items():
                    per.setdefault(op, []).append(v)
                if len(row) > 1:
                    per.setdefault("end_to_end", []).append(sum(row.values()))
        if "end_to_end" not in per and "hash" in per:
            per["end_to_end"] = per["hash"]
        for op, times in sorted(per.items()):
            s = sorted(times)
            out.append({
                "category": CAT[cid], "candidate_id": cid, "algorithm": ALG[cid],
                "parameter": d["parameter"], "backend": "RVA23_Assembly",
                "api": "reference", "operation": op, "samples": len(times),
                "mean_us": statistics.mean(times) / 1000,
                "median_us": statistics.median(times) / 1000,
                "p95_us": s[math.ceil(len(times) * .95) - 1] / 1000,
                "stdev_us": statistics.stdev(times) / 1000 if len(times) > 1 else 0,
                "min_us": min(times) / 1000, "max_us": max(times) / 1000})
    freq = Decimal(json.loads((ROOT / "benchmarks/overview-frequencies.json").read_text())["rva23"]["frequency_ghz"])
    for r in out:
        for m in ("mean", "median"):
            r[f"{m}_cycles_estimated"] = estimated_cycles(r[f"{m}_us"], freq)
    return out


if __name__ == "__main__":
    allrows = []
    for arg in sys.argv[1:]:
        cid, run_dir = arg.split("=", 1)
        allrows += rows_for(run_dir, cid)
    w = csv.DictWriter(sys.stdout, fieldnames=list(allrows[0].keys()))
    w.writeheader()
    for r in allrows:
        w.writerow(r)
