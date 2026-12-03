#!/usr/bin/env python3
"""Compare exported assembly arithmetic against the frozen scalar arithmetic."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import concurrent.futures

U16 = C.c_uint16
P16 = C.POINTER(U16)
U8 = C.c_uint8
P8 = C.POINTER(U8)
BASE = Path(__file__).resolve().parents[1]


def run(modules, output, native=False):
    rng = random.Random(0xF205720)
    results = []
    for label in json.loads((BASE / "implementation.json").read_text())["parameters"]:
        if native and "-CC-" in label:
            continue
        path = modules / "kem-20/lib" / f"lib{label}.so"
        lib = C.CDLL(str(path))
        cc = "-CC-" in label
        level = label.rsplit("-", 1)[1]
        core = BASE / "glue" / f"frost{'cc' if cc else ''}{level}.c"
        defines = dict(line.split()[1:3] for line in core.read_text().splitlines()
                       if line.startswith("#define PARAMS_"))
        n, r, s = (int(defines[key]) for key in ("PARAMS_N", "PARAMS_NBAR_R", "PARAMS_NBAR_S"))
        def vector(count):
            return (U16 * count)(*(rng.randrange(65536) for _ in range(count)))
        seed = (U8 * 32)(*(rng.randrange(256) for _ in range(32)))
        secret = vector(n * max(r, s))
        error = vector(n * max(r, s))
        b = vector(n * max(r, s))
        checks = []
        for name, reference, count, args, types in (
            ("frost_mul_add_as_plus_e", "pqf_frost_reference_as", n*r,
             (secret, error, seed), [P16, P16, P16, P8]),
            ("frost_mul_add_sa_plus_e", "pqf_frost_reference_sa", n*s,
             (secret, error, seed), [P16, P16, P16, P8]),
            ("frost_mul_bs", "pqf_frost_reference_bs", r*s,
             (b, secret), [P16, P16, P16]),
            ("frost_mul_add_sb_plus_e", "pqf_frost_reference_sb", r*s,
             (b, secret, error), [P16, P16, P16, P16]),
        ):
            a, z = (U16 * count)(), (U16 * count)()
            f, g = getattr(lib, name), getattr(lib, reference)
            f.argtypes = g.argtypes = types
            f(a, *args)
            g(z, *args)
            assert bytes(a) == bytes(z), (label, name)
            checks.append(name)
        dot = lib.pqf_frost_dot
        dot.argtypes = [P16, P16, C.c_size_t]
        dot.restype = U16
        axpy = lib.pqf_frost_axpy
        axpy.argtypes = [P16, P16, U16, C.c_size_t]
        for count in list(range(0, 65)) + [n]:
            a, b = vector(count), vector(count)
            expect = sum(x*y for x, y in zip(a, b)) & 65535
            assert dot(a, b, count) == expect, (label, "dot", count)
            scalar = rng.randrange(65536)
            expect = [(x+y*scalar) & 65535 for x, y in zip(a, b)]
            axpy(a, b, scalar, count)
            assert list(a) == expect, (label, "axpy", count)
        for bits in (128, 256):
            schedule = (U8 * (16 * (bits // 32 + 7)))()
            key = (U8 * (bits // 8))(*(rng.randrange(256) for _ in range(bits // 8)))
            getattr(lib, f"AES{bits}_load_schedule")(key, schedule)
            for length in (0, 16, 112, 128, 144, 256, 528):
                plain = (U8 * length)(*(rng.randrange(256) for _ in range(length)))
                a, z = (U8 * length)(), (U8 * length)()
                f = getattr(lib, f"AES{bits}_ECB_enc_sch")
                g = getattr(lib, f"pqf_frost_reference_aes{bits}")
                f.argtypes = g.argtypes = [P8, C.c_size_t, P8, P8]
                f(plain, length, schedule, a)
                g(plain, length, schedule, z)
                assert bytes(a) == bytes(z), (label, bits, length)
                f(plain, length, schedule, plain)
                assert bytes(plain) == bytes(z), (label, bits, "in-place", length)
        results.append({"parameter": label, "status": "pass", "matrix_checks": checks,
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        if native:
            # Alternate two public seeds on four worker threads. Every thread
            # destroys its bounded cache when exiting.
            seeds = [(U8 * 32)(*(rng.randrange(256) for _ in range(32))) for _ in range(2)]
            expected = []
            g = lib.pqf_frost_reference_sa
            g.argtypes = [P16, P16, P16, P8]
            for seed_case in seeds:
                z = (U16 * (n*s))()
                g(z, secret, error, seed_case)
                expected.append(bytes(z))
            f = lib.frost_mul_add_sa_plus_e
            f.argtypes = [P16, P16, P16, P8]
            def thread_case(index):
                for k in (0, 1, 0, 1):
                    a = (U16 * (n*s))()
                    f(a, secret, error, seeds[k])
                    assert bytes(a) == expected[k], (label, "thread", index, k)
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                list(pool.map(thread_case, range(4)))
            results[-1]["thread_seed_invalidation_checks"] = 16
        print(label, "differential pass", flush=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"schema": 1, "results": results}, indent=2) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--modules", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--native", action="store_true")
    a = p.parse_args()
    run(a.modules, a.output, a.native)
