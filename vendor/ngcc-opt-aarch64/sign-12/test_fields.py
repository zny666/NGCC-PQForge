#!/usr/bin/env python3
"""Differential GALAS arithmetic tests against the frozen reference module."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random


class Context(C.Structure):
    _fields_ = [(key, C.c_uint) for key in ("n", "nbits", "nbytes", "nlimbs")] + [
        ("phi", C.c_uint64 * 10)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference", type=Path, required=True)
    p.add_argument("--assembly", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    libs = [C.CDLL(str(path)) for path in (args.reference, args.assembly)]
    limb = C.POINTER(C.c_uint64)
    for lib in libs:
        lib.gf_init.argtypes = [C.POINTER(Context), C.c_uint]
        for op in ("gf_mul",):
            getattr(lib, op).argtypes = [C.POINTER(Context), limb, limb, limb]
        for op in ("gf_sqr", "gf_inv"):
            getattr(lib, op).argtypes = [C.POINTER(Context), limb, limb]
        lib.bf_mul_unreduced.argtypes = [limb, limb, limb, C.c_uint]
    rng = random.Random(0x47414c4153)
    count = 0
    for n in (64, 128, 160, 256, 384, 512):
        contexts = [Context(), Context()]
        for lib, ctx in zip(libs, contexts):
            if n == 64:
                ctx.n = ctx.nbits = 64
                ctx.nbytes, ctx.nlimbs = 8, 1
                ctx.phi[0], ctx.phi[1] = 0x1b, 1
            else:
                assert lib.gf_init(C.byref(ctx), n) == 0
        assert bytes(contexts[0]) == bytes(contexts[1])
        L, W = (n + 63)//64, (2*n + 63)//64
        def array(v):
            return (C.c_uint64 * L)(*((v >> (i*64)) & ((1 << 64)-1) for i in range(L)))
        cases = [(0, 0), (1, 1), ((1 << n)-1, (1 << n)-1)]
        cases += [(1 << bit, 1 << (n-1)) for bit in range(n)]
        cases += [(rng.getrandbits(n), rng.getrandbits(n)) for _ in range(256)]
        for index, (a, b) in enumerate(cases):
            for op in ("gf_mul", "gf_sqr", "bf_mul_unreduced"):
                values = []
                for lib, ctx in zip(libs, contexts):
                    aa, bb = array(a), array(b)
                    out = (C.c_uint64 * (W+2))()
                    out[W] = 0xfeedbaadbeef
                    if op == "gf_mul":
                        lib.gf_mul(C.byref(ctx), out, aa, bb)
                    elif op == "gf_sqr":
                        lib.gf_sqr(C.byref(ctx), out, aa)
                    else:
                        lib.bf_mul_unreduced(out, aa, bb, n)
                    assert out[W] == 0xfeedbaadbeef
                    values.append(list(out))
                assert values[0] == values[1], (n, index, op, values)
                count += 1
            # Both output aliases must preserve the submitted result.
            for which in (0, 1):
                aa, bb, expect = array(a), array(b), array(0)
                libs[0].gf_mul(C.byref(contexts[0]), expect, aa, bb)
                alias = aa if which == 0 else bb
                libs[1].gf_mul(C.byref(contexts[1]), alias, aa, bb)
                assert list(alias) == list(expect), (n, index, "alias", which)
                count += 1
            if index < 8:
                values = []
                for lib, ctx in zip(libs, contexts):
                    aa, out = array(a), array(0)
                    lib.gf_inv(C.byref(ctx), out, aa)
                    values.append(list(out))
                assert values[0] == values[1], (n, index, "inverse")
                count += 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({
        "status": "pass", "cases": count, "seed": "0x47414c4153",
        "fields": [64, 128, 160, 256, 384, 512],
        "modules_sha256": {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                           for path in (args.reference, args.assembly)}
    }, indent=2) + "\n")
    print(f"PASS {count} arithmetic and alias cases")


if __name__ == "__main__":
    main()
