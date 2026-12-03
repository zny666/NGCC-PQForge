#!/usr/bin/env python3
"""FIPS202 and SME lane validation with isolated kernel timing evidence."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import statistics
import time


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--optimized", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    base, opt = C.CDLL(str(args.baseline)), C.CDLL(str(args.optimized))
    rng = random.Random(20261203)
    u8, u64 = C.c_uint8, C.c_uint64
    checks = 0
    for bits, rate in ((128, 168), (256, 136)):
        f = getattr(opt, f"shake{bits}")
        f.argtypes = [C.c_void_p, C.c_ulonglong, C.c_void_p, C.c_ulonglong]
        for ilen in (0, 1, 34, rate-1, rate, rate+1, 1024, 8192):
            data = rng.randbytes(ilen)
            for olen in (0, 1, 16, rate-1, rate, rate+1, 5200):
                out = (u8 * olen)()
                f(out, olen, data, ilen)
                assert bytes(out) == getattr(hashlib, f"shake_{bits}")(data).digest(olen)
                checks += 1
    scalar = base.KeccakF1600_StatePermute
    one, two, eight = opt.pqf_frost_keccak, opt.pqf_frost_keccak2, opt.pqf_frost_keccak8
    one.argtypes = two.argtypes = eight.argtypes = [C.c_void_p]
    eight.restype = C.c_int
    for _ in range(32):
        lanes = [[rng.randrange(1 << 64) for i in range(25)] for k in range(8)]
        expected = []
        for lane in lanes:
            s = (u64 * 25)(*lane)
            scalar(s)
            expected.append(list(s))
        s = (u64 * 25)(*lanes[0])
        one(s)
        assert list(s) == expected[0]
        s2 = (u64 * 50)(*(lanes[k][i] for i in range(25) for k in range(2)))
        two(s2)
        assert list(s2) == [expected[k][i] for i in range(25) for k in range(2)]
        s8 = (u64 * 200)(*(lanes[k][i] for i in range(25) for k in range(8)))
        assert eight(s8) == 0, "512-bit SME path did not execute"
        assert list(s8) == [expected[k][i] for i in range(25) for k in range(8)]
        checks += 3
    rows = opt.pqf_frost_shake_rows8
    rows.argtypes = [C.c_void_p, C.c_size_t, C.c_void_p, C.c_size_t, C.c_uint]
    seed = rng.randbytes(32)
    for n in (512, 768, 1280, 1928, 2600):
        out = (u8 * (16*n))()
        rows(out, n, seed, 32, 192)
        for k in range(8):
            expected = hashlib.shake_128((192+k).to_bytes(2, "little") + seed).digest(2*n)
            assert bytes(out)[k*2*n:(k+1)*2*n] == expected
            checks += 1
    timings = {}
    s = (u64 * 200)()
    for name, f, lanes in (("scalar", scalar, 1), ("sha3", one, 1),
                            ("sha3x2", two, 2), ("smex8", eight, 8)):
        samples = []
        for _ in range(5):
            start = time.process_time_ns()
            for i in range(10000):
                f(s)
            samples.append((time.process_time_ns() - start) / 10000 / lanes)
        timings[name] = statistics.median(samples)
    n = 1280
    out = (u8 * (16*n))()
    samples = []
    for _ in range(5):
        start = time.process_time_ns()
        for i in range(100):
            rows(out, n, seed, 32, 0)
        samples.append((time.process_time_ns() - start) / 100)
    timings["rows8_1280_ns"] = statistics.median(samples)
    args.output.write_text(json.dumps({"status": "pass", "checks": checks,
                                      "cpu_kernel_ns": timings}, indent=2) + "\n")
    print(json.dumps(timings, indent=2))


if __name__ == "__main__":
    main()
