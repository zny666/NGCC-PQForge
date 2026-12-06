#!/usr/bin/env python3
"""Deferred only: integer-polynomial oracle, never uses the reference multiplier."""
import argparse
import ctypes as C
import random

MOD = {64: (4, 3, 1, 0), 128: (7, 2, 1, 0), 160: (5, 3, 2, 0),
       192: (7, 2, 1, 0), 256: (10, 5, 2, 0), 384: (16, 15, 6, 0),
       512: (8, 5, 2, 0), 576: (13, 4, 3, 0), 768: (19, 17, 4, 0)}
ABI_BYTES = {64: 8, 128: 16, 160: 32, 192: 32, 256: 32,
             384: 48, 512: 64, 576: 96, 768: 96}
RHS_BITS = {576: 192, 768: 256}


def multiply(a, b, bits):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a <<= 1
        b >>= 1
    modulus = (1 << bits) | sum(1 << k for k in MOD[bits])
    for i in range(p.bit_length() - 1, bits - 1, -1):
        if (p >> i) & 1:
            p ^= modulus << (i - bits)
    return p


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bridge", required=True)
    p.add_argument("--module", required=True)
    a = p.parse_args()
    bridge = C.CDLL(a.bridge)
    bridge.pqf_open.argtypes = [C.c_char_p]
    bridge.pqf_mul.argtypes = [C.c_uint, C.c_int, C.c_void_p, C.c_void_p, C.c_void_p]
    bridge.pqf_field_size.argtypes = [C.c_uint]
    bridge.pqf_field_size.restype = C.c_size_t
    assert bridge.pqf_open(a.module.encode()) == 0
    rng = random.Random(0x521160256)
    checks = 0
    for bits in MOD:
        n = bits // 8
        assert bridge.pqf_field_size(bits) == ABI_BYTES[bits]

        def check(x, y, narrow=0):
            nonlocal checks
            ab = C.create_string_buffer(x.to_bytes(n, "little"), n)
            bn = 8 if narrow else RHS_BITS.get(bits, bits) // 8
            bb = C.create_string_buffer(y.to_bytes(bn, "little"), bn)
            out = C.create_string_buffer(b"\xa5" * (n + 2), n + 2)
            code = bridge.pqf_mul(bits, narrow, ab, bb, C.byref(out, 1))
            assert code == 0, (bits, narrow, code, x, y)
            expected = multiply(x, y, bits).to_bytes(n, "little")
            assert out.raw == b"\xa5" + expected + b"\xa5", (bits, x, y)
            for buf in (ab, bb):
                # Narrow rhs is only 8 bytes, so alias it in a full-width scratch buffer.
                scratch = C.create_string_buffer(buf.raw + b"\0" * (n - len(buf.raw)), n)
                lhs = scratch if buf is ab else ab
                rhs = scratch if buf is bb else bb
                assert bridge.pqf_mul(bits, narrow, lhs, rhs, scratch) == 0
                assert scratch.raw == expected
            checks += 1

        mask = (1 << bits) - 1
        edges = [0, 1, mask, mask >> 1, int("aa" * n, 16), 1 << (bits - 1)]
        edges += [1 << i for i in (31, 32, 63, 64, 127, 128, 159) if i < bits]
        rhs_bits = RHS_BITS.get(bits, bits)
        rhs_mask = (1 << rhs_bits) - 1
        rhs_edges = sorted({y & rhs_mask for y in edges} |
                           {rhs_mask, 1 << (rhs_bits - 1)})
        for x in edges:
            for y in rhs_edges:
                check(x, y)
        # Exhaustive monomial products force every multiplication/reduction boundary.
        exponents = range(bits) if bits in (64, 160, 256) else sorted(
            {0, 1, 31, 32, 63, 64, bits // 2, bits - 2, bits - 1})
        for i in exponents:
            for j in sorted({j for j in exponents if j < rhs_bits} |
                            {rhs_bits - 2, rhs_bits - 1}):
                check(1 << i, 1 << j)
        for _ in range(4096):
            check(rng.getrandbits(bits), rng.getrandbits(rhs_bits))
            if bits in (128, 160, 192, 256):
                check(rng.getrandbits(bits), rng.getrandbits(64), 1)
    print(f"PASS integer GF oracle, alias/canary, header ABI: {checks} cases")


if __name__ == "__main__":
    main()
