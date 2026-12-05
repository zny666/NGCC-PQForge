#!/usr/bin/env python3
"""PARENT ONLY. Independent polynomial long division and hash transcripts.

No compiler, library or oracle execution is authorized during static delivery.
Requires both the command-line acknowledgement and parent-only environment gate.
"""
import argparse
import ctypes as C
import os
import random

MOD = {64: (4, 3, 1, 0), 384: (16, 15, 6, 0)}


def multiply(a, b, bits):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a <<= 1
        b >>= 1
    modulus = (1 << bits) | sum(1 << k for k in MOD[bits])
    for i in range(p.bit_length() - 1, bits - 1, -1):
        if p >> i & 1:
            p ^= modulus << (i - bits)
    return p


def power_sum(blocks, key, bits):
    value, power = 0, 1
    for block in reversed(blocks):
        value ^= multiply(power, block, bits)
        power = multiply(power, key, bits)
    return value


def horner(blocks, key, bits):
    value = blocks[0]
    for block in blocks[1:]:
        value = multiply(value, key, bits) ^ block
    return value


def blocks_reference(x, input_bits, bits):
    n = (input_bits + bits - 1) // bits
    width = bits // 8
    tail = input_bits % bits
    # Exact existing distinction: GF384 floor-byte, GF64 ceil-byte; no bit mask.
    used = width if not tail else (tail + 7) // 8 if bits == 64 else tail // 8
    blocks = [int.from_bytes(x[i * width:(i + 1) * width], "little") for i in range(n - 1)]
    blocks.append(int.from_bytes(x[(n - 1) * width:(n - 1) * width + used], "little"))
    return blocks


def buffer(data):
    return C.create_string_buffer(data, max(1, len(data)))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runtime-authorized", action="store_true")
    p.add_argument("--bridge", required=True)
    p.add_argument("--module", required=True)
    p.add_argument("--reference", action="store_true", help="Baseline has no new narrow/raw symbols")
    a = p.parse_args()
    if not a.runtime_authorized or os.environ.get("PQF_PARENT_RUNTIME_GATE") != "resolved384-parent-authorized":
        p.error("runtime forbidden: parent must set the gate and acknowledge --runtime-authorized")
    lib = C.CDLL(a.bridge)
    ptr = C.c_void_p
    lib.pqf_open.argtypes = [C.c_char_p]
    lib.pqf_field_size.restype = C.c_size_t
    lib.pqf_mul.argtypes = [C.c_uint, ptr, ptr, ptr]
    lib.pqf_raw.argtypes = [C.c_uint, ptr, ptr, ptr]
    lib.pqf_vole.argtypes = [ptr, ptr, ptr, C.c_uint, C.c_uint]
    lib.pqf_zk.argtypes = [ptr, ptr, ptr, ptr, C.c_uint, C.c_uint, ptr]
    assert lib.pqf_open(a.module.encode()) == 0
    assert lib.pqf_field_size() == 48
    assert lib.pqf_hash_b() == 2
    rng = random.Random(0x384F3845)
    checks = 0

    def check(x, y, kind):
        nonlocal checks
        width = {0: 48, 1: 8, 2: 16}[kind]
        expected = multiply(x, y, 384).to_bytes(48, "little")
        av, bv = x.to_bytes(48, "little"), y.to_bytes(width, "little")
        # Misaligned inputs/output and exact sentinels, then both aliases.
        ab, bb = buffer(b"\xa5" + av + b"\x5a"), buffer(b"\xa5" + bv + b"\x5a")
        out = buffer(b"\xa5" * 50)
        assert lib.pqf_mul(kind, C.byref(ab, 1), C.byref(bb, 1), C.byref(out, 1)) == 0
        assert out.raw == b"\xa5" + expected + b"\xa5", (kind, x, y)
        assert ab.raw == b"\xa5" + av + b"\x5a" and bb.raw == b"\xa5" + bv + b"\x5a"
        for alias in (0, 1):
            left, right = buffer(av), buffer(bv + bytes(48 - width))
            target = left if alias == 0 else right
            assert lib.pqf_mul(kind, left, right, target) == 0
            assert target.raw == expected
        if not a.reference and kind != 2:
            out = buffer(b"\xa5" * 50)
            assert lib.pqf_raw(kind, C.byref(ab, 1), C.byref(bb, 1), C.byref(out, 1)) == 0
            assert out.raw == b"\xa5" + expected + b"\xa5"
            for alias in (0, 1):
                left, right = buffer(av), buffer(bv + bytes(48 - width))
                target = left if alias == 0 else right
                assert lib.pqf_raw(kind, left, right, target) == 0
                assert target.raw == expected
        checks += 1

    kinds = (0, 2) if a.reference else (0, 1, 2)
    for kind in kinds:
        rhs_bits = {0: 384, 1: 64, 2: 128}[kind]
        # Full 147456, narrow 24576, retained 128-rhs 49152 monomial pairs.
        for i in range(384):
            for j in range(rhs_bits):
                check(1 << i, 1 << j, kind)
        lhs_edges = (0, 1, (1 << 384) - 1, 1 << 383, int("aa" * 48, 16), int("55" * 48, 16))
        rhs_edges = (0, 1, (1 << rhs_bits) - 1, 1 << (rhs_bits - 1))
        for x in lhs_edges:
            for y in rhs_edges:
                check(x, y, kind)
        for _ in range(4096):
            check(rng.getrandbits(384), rng.getrandbits(rhs_bits), kind)

    transcripts = 0
    # Every tail-bit residue, exact full blocks, one-block and page boundaries.
    cases = {(degree, ell) for degree in (1, 2, 3, 4) for ell in range(1, 385)}
    cases |= {(degree, ell) for degree in (1, 2, 3, 4)
              for ell in (0, 384, 768, 32760, 32768, 32776)}
    cases.discard((1, 0))  # Reference requires positive first_part_bits.
    for degree, ell in sorted(cases):
        first = ell + (degree - 1) * 384
        sd = bytes(rng.getrandbits(8) for _ in range(288))
        # Extra deterministic bytes expose accidental inclusion of tail bits.
        x = bytes(rng.getrandbits(8) for _ in range((first + 7) // 8 + 50))
        values = []
        for bits, offset in ((384, 192), (64, 240)):
            blocks = blocks_reference(x, first, bits)
            key = int.from_bytes(sd[offset:offset + bits // 8], "little")
            explicit = power_sum(blocks, key, bits)
            assert horner(blocks, key, bits) == explicit
            values.append(explicit)
        h0, h1 = values
        r = [int.from_bytes(sd[i * 48:(i + 1) * 48], "little") for i in range(4)]
        h2 = multiply(r[0], h0, 384) ^ multiply(r[1], h1, 384)
        h3 = multiply(r[2], h0, 384) ^ multiply(r[3], h1, 384)
        packed = h2.to_bytes(48, "little") + h3.to_bytes(48, "little")[:2]
        expected = bytes(v ^ w for v, w in zip(packed, x[first // 8:first // 8 + 50]))
        out = buffer(b"\xa5" * 52)
        assert lib.pqf_vole(C.byref(out, 1), buffer(sd), buffer(x), ell, degree) == 0
        assert out.raw == b"\xa5" + expected + b"\xa5", (degree, ell)
        transcripts += 1
    # Stream APIs are already Horner; exercise narrow updates and raises in all lanes.
    for lanes in (1, 2, 3):
        for count in (0, 1, 2, 3, 17, 65):
            sd = bytes(rng.getrandbits(8) for _ in range(192))
            s = int.from_bytes(sd[96:144], "little")
            t = int.from_bytes(sd[144:152], "little")
            r0, r1 = (int.from_bytes(sd[i * 48:(i + 1) * 48], "little") for i in (0, 1))
            v = [[rng.getrandbits(384) for _ in range(lanes)] for _ in range(count)]
            final = [rng.getrandbits(384) for _ in range(lanes)]
            raised = bytes(int(lanes > 1 and i % 3 == 1) for i in range(count))
            expected = b""
            for lane in range(lanes):
                blocks = [0 if lane == 0 and raised[i] else row[lane] for i, row in enumerate(v)]
                h0 = power_sum(blocks, s, 384)
                h1 = power_sum(blocks, t, 384)
                z = multiply(r0, h0, 384) ^ multiply(r1, h1, 384) ^ final[lane]
                expected += z.to_bytes(48, "little")
            data = b"".join(z.to_bytes(48, "little") for row in v for z in row)
            last = b"".join(z.to_bytes(48, "little") for z in final)
            out = buffer(b"\xa5" * (48 * lanes + 2))
            assert lib.pqf_zk(C.byref(out, 1), buffer(sd), buffer(data), buffer(last),
                              count, lanes, buffer(raised)) == 0
            assert out.raw == b"\xa5" + expected + b"\xa5", (lanes, count)
            transcripts += 1
    print(f"PASS independent GF384 arithmetic: {checks}; hash transcripts: {transcripts}")


if __name__ == "__main__":
    main()
