#!/usr/bin/env python3
"""Differential auxiliary/kernel tests; all build artifacts stay in --work."""
import argparse
import ctypes as ct
import hashlib
import json
from pathlib import Path
import random
import subprocess
import time
import statistics

ROOT = Path(__file__).resolve().parents[2]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    lib = ct.CDLL(str(path))
    for name in ("sm3hash", "pseudohash"):
        fn = getattr(lib, name)
        fn.argtypes = [ct.c_int, ct.c_void_p, ct.c_ulonglong, ct.c_void_p]
        fn.restype = ct.c_int
    lib.pseudoXOF.argtypes = [ct.c_ulonglong, ct.c_void_p,
                             ct.c_ulonglong, ct.c_void_p]
    lib.pseudoXOF.restype = ct.c_int
    return lib


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work", required=True, type=Path)
    p.add_argument("--ring", action="store_true")
    a = p.parse_args()
    a.work.mkdir(parents=True, exist_ok=True)
    baseline = a.work / "reference.so"
    optimized = a.work / "assembly.so"
    commands = [
        ["clang", "-O2", "-dynamiclib", str(ROOT / "ngcc/api/auxfunc.c"),
         "-o", str(baseline)],
        ["clang", "-O2", "-dynamiclib",
         "-I" + str(ROOT / "ngcc/api"),
         str(ROOT / "ngcc-opt-aarch64/kem-11/auxfunc_asm.c"),
         "-x", "assembler-with-cpp", str(ROOT / "ngcc-opt-aarch64/_shared/sm3.inc"),
         "-o", str(optimized)]
    ]
    if a.ring:
        commands[1].insert(1, "-DPQF_SM3_RING")
    for command in commands:
        subprocess.run(command, check=True)
    ref, opt = load(baseline), load(optimized)
    rng = random.Random(0x534d3304)
    msg = ct.create_string_buffer(rng.randbytes(32768))
    cases = 0
    digest = hashlib.sha256()

    def check(name, output_bits, bits):
        nonlocal cases
        n = (output_bits + 7) // 8
        left, right = ct.create_string_buffer(n + 32), ct.create_string_buffer(n + 32)
        ct.memset(left, 0xa5, n + 32)
        ct.memset(right, 0xa5, n + 32)
        r1 = getattr(ref, name)(output_bits, msg, bits, left)
        r2 = getattr(opt, name)(output_bits, msg, bits, right)
        assert r1 == r2 == 0 and left.raw == right.raw, (name, output_bits, bits)
        assert right.raw[n:] == b"\xa5" * 32
        digest.update(left.raw[:n])
        cases += 1

    for bits in list(range(2050)) + [4095, 4096, 4097, 8191, 8192, 131071, 262143]:
        check("sm3hash", 256, bits)
        for output in (512, 768, 1024):
            check("pseudohash", output, bits)
    for bits in list(range(1025)) + [2047, 2048, 2049, 4095, 8192, 262143]:
        for output in (0, 1, 7, 8, 255, 256, 257, 767, 768, 769,
                       1023, 1024, 1025, 2048):
            check("pseudoXOF", output, bits)
    # All output bit tails, and counters crossing 8/16-bit boundaries.
    for output in range(2050):
        check("pseudoXOF", output, rng.randrange(4096))
    for bits in (0, 1, 7, 8, 415, 416, 447, 448, 479, 480, 511, 512, 513, 4096):
        for output in (65535, 65536, 65537, 16777217):
            check("pseudoXOF", output, bits)
    # Non-IV state and independent lanes test feed-forward and transpose.
    opt.pqf_sm3_compress.argtypes = [ct.c_void_p, ct.c_void_p, ct.c_uint64]
    opt.pqf_sm3_compress4.argtypes = [ct.c_void_p, ct.c_void_p]
    for _ in range(128):
        states = [[rng.getrandbits(32) for _ in range(8)] for _ in range(4)]
        blocks = [rng.randbytes(64) for _ in range(4)]
        s = (ct.c_uint32 * 32)(*(states[l][w] for w in range(8) for l in range(4)))
        words = (ct.c_uint32 * 64)(*(
            int.from_bytes(blocks[l][w*4:w*4+4], "big")
            for w in range(16) for l in range(4)))
        opt.pqf_sm3_compress4(s, words)
        for lane in range(4):
            scalar = (ct.c_uint32 * 8)(*states[lane])
            block = ct.create_string_buffer(blocks[lane])
            opt.pqf_sm3_compress(scalar, block, 1)
            assert list(scalar) == [s[w*4+lane] for w in range(8)]
        cases += 1

    speed = []
    for name, out, bits in (("sm3hash", 256, 256), ("sm3hash", 256, 8192),
                            ("pseudoXOF", 8192, 256), ("pseudoXOF", 8192, 8192),
                            ("pseudoXOF", 65536, 256), ("pseudohash", 1024, 256)):
        buf = ct.create_string_buffer((out + 7)//8)
        samples = [[], []]
        iterations = 1000
        for trial in range(9):
            for index in (trial % 2, 1 - trial % 2):
                fn = getattr((ref, opt)[index], name)
                start = time.perf_counter_ns()
                for _ in range(iterations):
                    fn(out, msg, bits, buf)
                samples[index].append((time.perf_counter_ns() - start) / iterations)
        speed.append({"function": name, "input_bits": bits, "output_bits": out,
                      "iterations": iterations, "samples_ns": samples,
                      "median_speedup": statistics.median(samples[0]) /
                                        statistics.median(samples[1])})
    record = {"cases": cases, "pass": True, "reference_output_sha256": digest.hexdigest(),
              "commands": commands, "baseline_sha256": sha(baseline),
              "optimized_sha256": sha(optimized), "speed": speed,
              "scope": "ctypes call-inclusive, serial, unpinned; not end-to-end"}
    (a.work / "differential.json").write_text(json.dumps(record, indent=2) + "\n")
    print(f"PASS {cases} differential cases", flush=True)
    for row in speed:
        print(row["function"], row["input_bits"], row["output_bits"],
              round(row["median_speedup"], 3))


if __name__ == "__main__":
    main()
