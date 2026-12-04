#!/usr/bin/env python3
"""Deferred isolated-process protocol comparison plus independent integer AES."""
import argparse
import ctypes as C
import json
import subprocess
import sys
from pathlib import Path


def gm(a, b):
    z = 0
    for _ in range(8):
        z ^= a if b & 1 else 0
        a = ((a << 1) ^ (0x11b if a & 128 else 0)) & 255
        b >>= 1
    return z


def sb(x):
    z, base, exponent = 1, x, 254
    while exponent:
        if exponent & 1:
            z = gm(z, base)
        base = gm(base, base)
        exponent >>= 1
    return z ^ ((z << 1 | z >> 7) & 255) ^ \
        ((z << 2 | z >> 6) & 255) ^ ((z << 3 | z >> 5) & 255) ^ \
        ((z << 4 | z >> 4) & 255) ^ 0x63


SBOX = tuple(sb(x) for x in range(256))


def aes(key, plaintext):
    assert len(key) in (24, 32) and len(plaintext) == 16
    nk = len(key) // 4
    rounds = nk + 6
    words = [list(key[i:i + 4]) for i in range(0, len(key), 4)]
    rc = 1
    for i in range(nk, 4 * (rounds + 1)):
        t = words[-1][:]
        if i % nk == 0:
            t = [SBOX[x] for x in t[1:] + t[:1]]
            t[0] ^= rc
            rc = gm(rc, 2)
        elif nk == 8 and i % nk == 4:
            t = [SBOX[x] for x in t]
        words.append([a ^ b for a, b in zip(words[i - nk], t)])
    state = list(plaintext)
    for r in range(rounds + 1):
        if r:
            state = [SBOX[x] for x in state]
            state = [state[4 * ((c + row) % 4) + row]
                     for c in range(4) for row in range(4)]
            if r < rounds:
                mixed = []
                for c in range(4):
                    a, b, d, e = state[4 * c:4 * c + 4]
                    mixed += [gm(a, 2) ^ gm(b, 3) ^ d ^ e,
                              a ^ gm(b, 2) ^ gm(d, 3) ^ e,
                              a ^ b ^ gm(d, 2) ^ gm(e, 3),
                              gm(a, 3) ^ b ^ d ^ gm(e, 2)]
                state = mixed
        rk = sum(words[4 * r:4 * r + 4], [])
        state = [x ^ y for x, y in zip(state, rk)]
    return bytes(state)


def buf(data):
    return C.create_string_buffer(data, max(1, len(data)))


def emit(path, parameter, full_rejection):
    lib = C.CDLL(path)
    ptr, ull = C.c_void_p, C.c_ulonglong
    for name, types in {
        "enc": [ptr, ptr, ptr, C.c_uint],
        "prg": [ptr, ptr, C.c_uint32, ptr, C.c_uint, C.c_size_t],
        "tccr_hash": [ptr, ptr, ptr, ptr, C.c_uint],
        "init_random_number": [ptr, ptr, ull],
        "get_random_number": [ptr, ptr, ull],
        "sig_keygen": [ptr, ptr, ptr, ptr],
        "sig_sign": [ptr, ull, ptr, ull, ptr, ptr],
        "sig_verify": [ptr, ull, ptr, ull, ptr, ull],
    }.items():
        getattr(lib, name).argtypes = types
    records = {"parameter": parameter}
    csp = int(parameter.split("-")[-1][:-1])
    if csp in (160, 256):
        key = bytes(range(csp // 8))
        enc_key = key + bytes((24 if csp == 160 else 32) - len(key))
        iv = bytes(range(15))
        ciphertext = buf(bytes(16))
        block = bytes(range(16))
        lib.enc(buf(enc_key), buf(block), ciphertext, csp)
        assert ciphertext.raw == aes(enc_key, block)
        # Both FIPS-197 published standard cipher examples validate the oracle itself.
        vectors = [
            (bytes(range(24)), "dda97ca4864cdfe06eaf70a0ec0d7191"),
            (bytes(range(32)), "8ea2b7ca516745bfeafc49904b496089"),
        ]
        for k, expected in vectors:
            assert aes(k, bytes.fromhex("00112233445566778899aabbccddeeff")) == bytes.fromhex(expected)
        for tweak in (0, 1, 254, 255, 256, 0xffffffff):
            for length in (0, 1, 15, 16, 17, 63, 64, 65, 4095, 4096, 4113):
                out = buf(bytes(length))
                lib.prg(buf(key), buf(iv), tweak, out, csp, length)
                expected = b"".join(aes(enc_key, iv + bytes([(tweak + i) & 255]))
                                    for i in range((length + 15) // 16))[:length]
                assert out.raw[:length] == expected, (csp, tweak, length)
        for pattern in (0, 1, 255):
            x = bytes([pattern]) * (csp // 8)
            s = bytes(range(csp // 8))
            xb = bytes(a ^ b for a, b in zip(x, s))
            k = xb[15:] + iv
            k += bytes((24 if csp == 160 else 32) - len(k))
            expected = b""
            for i in range(2):
                pt = bytes([i]) + xb[:15]
                expected += bytes(a ^ b for a, b in zip(aes(k, pt), pt))
            out = buf(bytes(len(x)))
            lib.tccr_hash(buf(x), buf(s), buf(iv), out, csp)
            assert out.raw == expected[:len(x)]
        records["independent_aes_prg_tccr"] = "PASS"
    ctx = (C.c_ubyte * 165).in_dll(lib, "drng_algorithm")
    seed = buf(bytes(range(55)))
    assert lib.init_random_number(ctx, seed, 55) == 0
    records["drng"] = []
    for bits in (0, 1, 7, 8, 9, 159, 160, 161, 255, 256, 257, 511, 512, 513, 8193):
        out = buf(b"\xa5" * ((bits + 7) // 8))
        code = lib.get_random_number(ctx, out, bits)
        records["drng"].append([bits, code, out.raw.hex(), bytes(ctx).hex()])
    assert lib.init_random_number(ctx, seed, 55) == 0
    sizes = []
    for name in ("pk", "sk", "sn"):
        f = getattr(lib, f"sig_get_{name}_len_bytes")
        f.restype = ull
        sizes.append(f())
    records["sizes"] = sizes
    pk, sk, sn = [buf(bytes(n)) for n in sizes]
    pkl, skl, snl = [ull(n) for n in sizes]
    assert lib.sig_keygen(pk, C.byref(pkl), sk, C.byref(skl)) == 0
    assert [pkl.value, skl.value] == sizes[:2]
    records["keys"] = [pk.raw.hex(), sk.raw.hex(), bytes(ctx).hex()]
    records["signatures"] = []
    for length in (0, 1, 56, 257):
        message = bytes(i & 255 for i in range(length))
        m = buf(message)
        assert lib.sig_sign(sk, skl.value, m, length, sn, C.byref(snl)) == 0
        assert snl.value == sizes[2]
        assert lib.sig_verify(pk, pkl.value, sn, snl.value, m, length) == 0
        rejection = []
        state_before = bytes(ctx)
        signature_before = sn.raw
        for badlen in (0, skl.value - 1, skl.value + 1):
            code = lib.sig_sign(sk, badlen, m, length, sn, C.byref(snl))
            assert code != 0 and bytes(ctx) == state_before and sn.raw == signature_before
            rejection.append(["sk_length", badlen, code])
        for badpk, badsn, badmsg, badmsglen in ((None, sn, m, length),
                                               (pk, None, m, length),
                                               (pk, sn, None, 1)):
            code = lib.sig_verify(badpk, pkl.value, badsn, snl.value, badmsg, badmsglen)
            assert code != 0
            rejection.append(["null_verify", code])
        for pklen, siglen in ((0, snl.value), (pkl.value - 1, snl.value),
                              (pkl.value + 1, snl.value), (pkl.value, 0),
                              (pkl.value, snl.value - 1), (pkl.value, snl.value + 1)):
            code = lib.sig_verify(pk, pklen, sn, siglen, m, length)
            assert code != 0
            rejection.append(code)
        mutated = buf(message + b"\x80") if not length else buf(bytes([message[0] ^ 128]) + message[1:])
        code = lib.sig_verify(pk, pkl.value, sn, snl.value, mutated, max(1, length))
        assert code != 0
        rejection.append(code)
        indices = range(snl.value) if full_rejection and length == 56 else sorted(
            {0, 1, csp // 8 - 1, csp // 8, snl.value // 2, snl.value - 2, snl.value - 1})
        saved = sn.raw
        for i in sorted({0, csp // 8 - 1, csp // 8, pkl.value - 1}):
            bad = bytearray(pk.raw)
            bad[i] ^= 128
            code = lib.sig_verify(buf(bytes(bad)), pkl.value, sn, snl.value, m, length)
            assert code != 0
            rejection.append(["pk_corruption", i, code])
        for i in indices:
            bad = bytearray(saved)
            bad[i] ^= 1
            code = lib.sig_verify(pk, pkl.value, buf(bytes(bad)), snl.value, m, length)
            assert code != 0, ("accepted corruption", i)
            rejection.append([i, code])
        records["signatures"].append([length, sn.raw.hex(), bytes(ctx).hex(), rejection])
    print(json.dumps(records, sort_keys=True))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--baseline")
    p.add_argument("--optimized")
    p.add_argument("--parameter", required=True)
    p.add_argument("--emit")
    p.add_argument("--full-rejection", action="store_true")
    p.add_argument("--output")
    a = p.parse_args()
    if a.emit:
        emit(a.emit, a.parameter, a.full_rejection)
        return
    assert a.baseline and a.optimized
    outputs = []
    for module in (a.baseline, a.optimized):
        cmd = [sys.executable, __file__, "--emit", module, "--parameter", a.parameter]
        if a.full_rejection:
            cmd.append("--full-rejection")
        outputs.append(json.loads(subprocess.check_output(cmd)))
    assert outputs[0] == outputs[1], "protocol/randomness/packing/rejection mismatch"
    if a.output:
        Path(a.output).write_text(json.dumps({"pass": True, "baseline": outputs[0],
                                             "optimized": outputs[1]}, sort_keys=True) + "\n")
    print("PASS isolated protocol comparison:", a.parameter)


if __name__ == "__main__":
    main()
