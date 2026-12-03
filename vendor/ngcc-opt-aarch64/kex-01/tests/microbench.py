"""Exploratory operator timing, never an end-to-end qualification."""
import argparse
import ctypes as C
import json
from pathlib import Path
import statistics
import time

p = argparse.ArgumentParser()
p.add_argument("--baseline", type=Path, required=True)
p.add_argument("--optimized", type=Path, required=True)
p.add_argument("--output", type=Path, required=True)
a = p.parse_args()
rows = []
for mode, n, k in ((128, 256, 2), (256, 256, 4), (512, 512, 4)):
    for name in ("DKE_gen_matrix", "DKE_getsecretA", "DKE_ntt", "DKE_invntt",
                 "DKE_poly_basemul_montgomery", "sm3hash", "pseudoXOF"):
        times = []
        for root in (a.baseline, a.optimized):
            lib = C.CDLL(str(root / f"kex-01/lib/libADKEX-{mode}.so"))
            buf = (C.c_int16 * (n*k*k))()
            seed = C.create_string_buffer(bytes(range(64)))
            other = (C.c_int16 * n)(*[i % 17 for i in range(n)])
            output = C.create_string_buffer(1024)
            f = getattr(lib, name)
            args = {
                "DKE_gen_matrix": (buf, seed, 0),
                "DKE_getsecretA": (buf, seed, 0),
                "DKE_ntt": (buf,),
                "DKE_invntt": (buf,),
                "DKE_poly_basemul_montgomery": (buf, other, other),
                "sm3hash": (256, seed, C.c_ulonglong(256), output),
                "pseudoXOF": (C.c_ulonglong(1024), seed, C.c_ulonglong(256), output),
            }[name]
            samples = []
            for batch in range(7):
                start = time.perf_counter_ns()
                for _ in range(1000): f(*args)
                samples.append((time.perf_counter_ns() - start) / 1000)
            times.append(statistics.median(samples))
        rows.append({"mode": mode, "operation": name, "baseline_ns": times[0],
                     "optimized_ns": times[1], "speedup": times[0]/times[1]})
a.output.write_text(json.dumps(rows, indent=2) + "\n")
for row in rows:
    print(row)
