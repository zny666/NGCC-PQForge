#!/usr/bin/env python3
"""Parent-agent entry point: check a BUILT BRA module against a bit oracle."""
import argparse
import ctypes
import random


WORD_MASK = (1 << 64) - 1
WORD = ctypes.c_uint64
PTR = ctypes.POINTER(WORD)


def product(a, b, m):
    # The submitted multiplier reads only m bits of its first operand.
    a &= (1 << m) - 1
    out = 0
    for bit in range(m):
        if (a >> bit) & 1:
            out ^= b << bit
    return out


def fold(raw, m):
    e = [(raw >> (64 * i)) & WORD_MASK for i in range(4)]
    if m == 67:
        tmp = (e[1] >> 62) ^ ((e[2] << 2) & WORD_MASK)
        hi = e[1] ^ tmp ^ (tmp >> 3) ^ (tmp >> 4) ^ (tmp >> 5)
        tmp = (hi >> 3) ^ ((e[2] << 61) & WORD_MASK)
        lo = e[0] ^ tmp ^ (tmp << 1) ^ (tmp << 2) ^ (tmp << 5)
    elif m == 83:
        tmp = e[2] >> 12
        hi = e[1] ^ tmp ^ (tmp >> 3) ^ (tmp >> 5) ^ (tmp >> 7)
        tmp = (hi >> 19) ^ ((e[2] << 45) & WORD_MASK)
        lo = e[0] ^ tmp ^ (tmp << 2) ^ (tmp << 4) ^ (tmp << 7)
    else:
        tmp = (e[2] >> 62) ^ ((e[3] << 2) & WORD_MASK)
        hi = e[1] ^ tmp ^ (tmp >> 1)
        tmp = (hi >> 63) ^ ((e[2] << 1) & WORD_MASK)
        lo = e[0] ^ tmp ^ (tmp << 1)
    return (lo & WORD_MASK) | ((hi & ((1 << (m - 64)) - 1)) << 64)


def mul(a, b, m):
    return fold(product(a, b, m), m)


def inverse(e, m, alias):
    tmp = e
    for _ in range(m - 2):
        out = mul(tmp, tmp, m)
        # Exact submitted o == e behavior, rather than a new inverse chain.
        if alias:
            e = out
        tmp = mul(out, e, m)
    return mul(tmp, tmp, m)


def nth_root(e, n, m):
    exp = ((n * (m - 1)) & 0xFFFFFFFF) % m
    for _ in range(exp):
        e = mul(e, e, m)
    return e


def words(value, count):
    return (WORD * count)(*[(value >> (64 * i)) & WORD_MASK for i in range(count)])


def value(buf, count):
    return sum(int(buf[i]) << (64 * i) for i in range(count))


def bind(lib, name, arity):
    fn = getattr(lib, name)
    fn.argtypes = [PTR] * arity
    fn.restype = None
    return fn


def check(lib, m, samples):
    raw_words = 4 if m == 127 else 3
    sentinel = 0xC9A14B372ED6058F
    multiply = bind(lib, "rbc_elt_mul", 3)
    square = bind(lib, "rbc_elt_sqr", 2)
    raw_mul = bind(lib, "rbc_elt_ur_mul", 3)
    raw_sqr = bind(lib, "rbc_elt_ur_sqr", 2)
    inv = bind(lib, "rbc_elt_inv", 2)
    root = getattr(lib, "rbc_elt_nth_root")
    root.argtypes = [PTR, PTR, ctypes.c_uint32]
    root.restype = None
    rng = random.Random(0xB6A + m)
    mask = (1 << m) - 1
    cases = [0, 1, mask, 1 << (m - 1), 1 << 63, 1 << 64]
    cases += [1 << i for i in range(m)]
    cases += [rng.getrandbits(m) for _ in range(samples)]
    # Noncanonical input checks ensure no extra assumptions in the assembly.
    cases += [(1 << 128) - 1, 1 << m]
    for index, a in enumerate(cases):
        b = cases[(index * 13 + 1) % len(cases)]
        aa, bb = words(a, 4), words(b, 4)
        out = words(0, 5)
        out[raw_words] = sentinel
        raw_mul(out, aa, bb)
        raw_mask = (1 << (64 * raw_words)) - 1
        assert value(out, raw_words) == product(a, b, m) & raw_mask, ("raw_mul", m, index)
        assert out[raw_words] == sentinel, ("raw_mul guard", m, index)
        raw_sqr(out, aa)
        assert value(out, raw_words) == product(a, a, m) & raw_mask, ("raw_sqr", m, index)
        assert out[raw_words] == sentinel, ("raw_sqr guard", m, index)
        multiply(out, aa, bb)
        assert value(out, 2) == mul(a, b, m), ("mul", m, index)
        square(out, aa)
        assert value(out, 2) == mul(a, a, m), ("sqr", m, index)
        multiply(aa, aa, bb)
        assert value(aa, 2) == mul(a, b, m), ("mul alias a", m, index)
        aa = words(a, 4)
        multiply(bb, aa, bb)
        assert value(bb, 2) == mul(a, b, m), ("mul alias b", m, index)
        square(aa, aa)
        assert value(aa, 2) == mul(a, a, m), ("sqr alias", m, index)

    for a in [0, 1, mask] + [rng.getrandbits(m) for _ in range(8)]:
        aa, out = words(a, 2), words(0, 2)
        inv(out, aa)
        assert value(out, 2) == inverse(a, m, False), ("inv", m)
        inv(aa, aa)
        assert value(aa, 2) == inverse(a, m, True), ("inv alias", m)
        for n in (0, 1, 2, m - 1, m, 0xFFFFFFFF):
            aa = words(a, 2)
            root(out, aa, n)
            assert value(out, 2) == nth_root(a, n, m), ("root", m, n)
            root(aa, aa, n)
            assert value(aa, 2) == nth_root(a, n, m), ("root alias", m, n)
    print(f"PASS GF(2^{m}): {len(cases)} product cases, alias/guard/inverse/root")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", help="Built libBRA-128/256/512.so")
    parser.add_argument("--field", type=int, choices=(67, 83, 127), required=True)
    parser.add_argument("--samples", type=int, default=64)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("--samples must be positive")
    check(ctypes.CDLL(args.library), args.field, args.samples)


if __name__ == "__main__":
    main()
