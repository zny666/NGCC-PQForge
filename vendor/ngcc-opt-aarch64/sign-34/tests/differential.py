#!/usr/bin/env python3
"""Independent field-arithmetic and byte-exact API differential checks.

This script never builds anything or measures performance. The parent supplies
an already built kernel library and/or reference/optimized module roots.
API libraries run in separate processes to prevent symbol interposition.
"""
import argparse
import ctypes as C
import json
from pathlib import Path
import random
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
U32 = C.c_uint32
U64 = C.c_ulonglong
P32 = C.POINTER(U32)
R = 1 << 32


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def read_tables(path, prefix, table_prefix):
    text = path.read_text()

    def constant(name):
        hit = re.search(rf"^#define\s+{name}\s+(\d+)u?\b", text, re.M)
        require(hit is not None, ("constant", path, name))
        return int(hit[1])

    def table(name):
        hit = re.search(rf"\b{name}\[[^\]]+\]\s*=\s*\{{([^}}]+)\}}", text, re.S)
        require(hit is not None, ("table", path, name))
        return [int(value) for value in re.findall(r"\b(\d+)u\b", hit[1])]

    return (constant(prefix), constant(prefix + "_Q0I"),
            constant(prefix + "_R2"), constant(prefix + "_INV_N_MONTY"),
            table(table_prefix + "_GMb"), table(table_prefix + "_iGMb"))


def transform(values, roots, q, inverse=False, scale=None):
    """Oracle uses mathematical mod, not SIMD masks, limb products or carries."""
    a = values.copy()
    n = len(a)
    rinv = pow(R, -1, q)
    widths = (range(n.bit_length() - 2, -1, -1) if inverse
              else range(n.bit_length() - 1))
    for level in widths:
        m = 1 << level
        ht = n // (2 * m)
        for i in range(m):
            s = roots[m + i] * rinv % q
            base = i * 2 * ht
            for j in range(base, base + ht):
                u, v = a[j], a[j + ht]
                if inverse:
                    a[j], a[j + ht] = (u + v) % q, (u - v) * s % q
                else:
                    v = v * s % q
                    a[j], a[j + ht] = (u + v) % q, (u - v) % q
    if inverse:
        a = [value * scale * rinv % q for value in a]
    return a


class GuardedWords:
    def __init__(self, values, skew=0):
        self.count = len(values)
        self.offset = 32 + skew
        self.raw = C.create_string_buffer(self.offset + self.count * 4 + 32)
        C.memset(self.raw, 0xA5, C.sizeof(self.raw))
        self.ptr = C.cast(C.byref(self.raw, self.offset), P32)
        for i, value in enumerate(values):
            self.ptr[i] = value

    def result(self):
        require(self.raw.raw[:self.offset] == b"\xa5" * self.offset, "underwrite")
        require(self.raw.raw[self.offset + self.count * 4:] == b"\xa5" * 32,
                "overwrite")
        return [self.ptr[i] for i in range(self.count)]


def kernel_checks(library, rounds):
    lib = C.CDLL(str(library.resolve()))
    lib.yy_ntt_forward.argtypes = [P32, P32, U32, U32, U32]
    lib.yy_ntt_inverse.argtypes = [P32, P32, U32, U32, U32, U32]
    lib.yy_ntt_mul.argtypes = [P32, P32, P32, U32, U32, U32]
    lib.yy_ntt_mul_normal.argtypes = [P32, P32, P32, U32, U32, U32, U32]
    lib.yy_ntt_muladd.argtypes = [P32] * 5 + [U32] * 3
    lib.yy_ntt_scale.argtypes = [P32, U32, U32, U32, U32]
    for name in ("forward", "inverse", "mul", "mul_normal", "muladd", "scale"):
        getattr(lib, "yy_ntt_" + name).restype = None
    rng = random.Random(34029089)
    checks = 0
    ref = ROOT / "vendor/ngcc/sign-34/Implementations/Reference_Implementation"
    for degree in (512, 1024, 2048):
        for filename, prefix, table_prefix in (
                ("ntttable.h", "QNTT", "qntt"),
                ("sign_ntttable.h", "Q2NTT", "q2ntt")):
            q, qi, r2, inv_n, gm, igm = read_tables(
                ref / f"yuanyang-{degree}" / filename, prefix, table_prefix)
            require(len(gm) == len(igm) == degree, "table-size")
            require(q * qi % R == R - 1, "Montgomery-constant")
            roots = (U32 * degree)(*gm)
            inverse_roots = (U32 * degree)(*igm)
            edges = [0, 1, 2, q // 2, q // 2 + 1, q - 2, q - 1]
            for logn in range(degree.bit_length()):
                n = 1 << logn
                scale = (inv_n << (degree.bit_length() - 1 - logn)) % q
                for trial in range(rounds):
                    source = ([edges[i % len(edges)] for i in range(n)]
                              if trial == 0 else [rng.randrange(q) for _ in range(n)])
                    for inverse in (False, True):
                        data = GuardedWords(source, (trial % 4) * 4)
                        if inverse:
                            lib.yy_ntt_inverse(data.ptr, inverse_roots, logn, q, qi, scale)
                        else:
                            lib.yy_ntt_forward(data.ptr, roots, logn, q, qi)
                        expected = transform(source, igm if inverse else gm, q,
                                             inverse, scale)
                        require(data.result() == expected,
                                ("transform", degree, prefix, logn, trial, inverse))
                        checks += 1
                    if n < 4:
                        continue
                    operands = [[rng.choice(edges) if trial == 0 else rng.randrange(q)
                                 for _ in range(n)] for _ in range(4)]
                    rinv = pow(R, -1, q)
                    for normal in (False, True):
                        expected = [(a * b if normal else a * b * rinv) % q
                                    for a, b in zip(*operands[:2])]
                        for alias in (None, 0, 1):
                            arrays = [GuardedWords(a, (trial % 4) * 4) for a in operands[:2]]
                            out = GuardedWords([0] * n) if alias is None else arrays[alias]
                            fn = lib.yy_ntt_mul_normal if normal else lib.yy_ntt_mul
                            args = [out.ptr, arrays[0].ptr, arrays[1].ptr, n, q, qi]
                            if normal:
                                args.append(r2)
                            fn(*args)
                            require(out.result() == expected, ("mul", normal, alias, n))
                            for i, a in enumerate(arrays):
                                require(a.result() == (expected if alias == i else operands[i]),
                                        ("mul-input", normal, alias, i))
                            checks += 1
                    expected = [(a * b + c * d) * rinv % q
                                for a, b, c, d in zip(*operands)]
                    for alias in (None, 0, 1, 2, 3):
                        arrays = [GuardedWords(a) for a in operands]
                        out = GuardedWords([0] * n) if alias is None else arrays[alias]
                        lib.yy_ntt_muladd(out.ptr, *(a.ptr for a in arrays), n, q, qi)
                        require(out.result() == expected, ("muladd", alias, n))
                        for i, a in enumerate(arrays):
                            require(a.result() == (expected if alias == i else operands[i]),
                                    ("muladd-input", alias, i))
                        checks += 1
                    for factor in (0, r2, q - 1):
                        data = GuardedWords(source)
                        lib.yy_ntt_scale(data.ptr, n, factor, q, qi)
                        require(data.result() == [x * factor * rinv % q for x in source],
                                ("scale", n, factor))
                        checks += 1
    return checks


def api_worker(path, rounds):
    lib = C.CDLL(str(path.resolve()), mode=C.RTLD_LOCAL)
    for name in ("pk", "sk", "sn"):
        getattr(lib, f"sig_get_{name}_len_bytes").restype = U64
    lib.ngcc_seed.argtypes = [C.c_void_p, U64]
    lib.ngcc_random.argtypes = [C.c_void_p, U64]
    lib.sig_keygen.argtypes = [C.c_void_p, C.POINTER(U64)] * 2
    lib.sig_sign.argtypes = [C.c_void_p, U64, C.c_void_p, U64,
                            C.c_void_p, C.POINTER(U64)]
    lib.sig_verify.argtypes = [C.c_void_p, U64] * 3
    lib.init_random_number.argtypes = [C.c_void_p, C.c_void_p, U64]
    lib.get_random_number.argtypes = [C.c_void_p, C.c_void_p, U64]
    for name in ("ngcc_seed", "ngcc_random", "sig_keygen", "sig_sign", "sig_verify",
                 "init_random_number", "get_random_number"):
        getattr(lib, name).restype = C.c_int
    rng = random.Random(34029089)
    sizes = [int(getattr(lib, f"sig_get_{name}_len_bytes")()) for name in ("pk", "sk", "sn")]
    require(all(0 < n < (1 << 24) for n in sizes), ("sizes", sizes))
    transcript = {"sizes": sizes, "drng": [], "api": []}

    # Explicit context checks cover the entire 165-byte state, not just output.
    for seedlen in (0, 1, 32, 55, 56, 128):
        seed = C.create_string_buffer(rng.randbytes(seedlen))
        ctx = C.create_string_buffer(165)
        rc = lib.init_random_number(ctx, seed, seedlen)
        require(rc == 0, ("drng-init", seedlen, rc))
        transcript["drng"].append([rc, ctx.raw.hex()])
        for carry in (None, b"\xff" * 55, b"\0" + b"\xff" * 54, bytes(55)):
            if carry is not None:
                C.memmove(ctx, carry, 55)
            for bits in (0, 1, 7, 8, 9, 255, 256, 257, 511, 512, 513, 8199):
                count = (bits + 7) // 8
                out = C.create_string_buffer(count + 32)
                C.memset(out, 0xA5, C.sizeof(out))
                rc = lib.get_random_number(ctx, out, bits)
                require(rc == 0 and out.raw[count:] == b"\xa5" * 32,
                        ("drng-output", bits, rc))
                transcript["drng"].append([rc, out.raw.hex(), ctx.raw.hex()])

    def output_buffer(count):
        buf = C.create_string_buffer(count + 32)
        C.memset(buf, 0xA5, C.sizeof(buf))
        return buf

    def random_tail():
        tail = C.create_string_buffer(64)
        rc = lib.ngcc_random(tail, 512)
        require(rc == 0, ("random-tail", rc))
        return tail.raw.hex()

    for trial in range(rounds):
        seed = C.create_string_buffer(rng.randbytes(48))
        require(lib.ngcc_seed(seed, 48) == 0, "seed")
        pk, sk = output_buffer(sizes[0]), output_buffer(sizes[1])
        pkl, skl = U64(sizes[0]), U64(sizes[1])
        rc = lib.sig_keygen(pk, C.byref(pkl), sk, C.byref(skl))
        require(rc == 0 and pkl.value <= sizes[0] and skl.value <= sizes[1],
                ("keygen", rc, pkl.value, skl.value))
        require(pk.raw[sizes[0]:] == sk.raw[sizes[1]:] == b"\xa5" * 32,
                "keygen-overrun")
        record = {"keygen": [rc, pkl.value, skl.value, pk.raw.hex(), sk.raw.hex(),
                             random_tail()], "sign": []}
        for mlen in (0, 1, 31, 32, 33, 168, 257, 1024):
            msg = C.create_string_buffer(rng.randbytes(mlen))
            sn = output_buffer(sizes[2])
            snl = U64(sizes[2])
            rc = lib.sig_sign(sk, skl.value, msg, mlen, sn, C.byref(snl))
            require(rc == 0 and snl.value <= sizes[2], ("sign", trial, mlen, rc))
            require(sn.raw[sizes[2]:] == b"\xa5" * 32, "sign-overrun")
            ok = lib.sig_verify(pk, pkl.value, sn, snl.value, msg, mlen)
            require(ok == 0, ("verify", trial, mlen, ok))
            invalid = []
            for index in (0, snl.value // 2, snl.value - 1):
                bad = C.create_string_buffer(sn.raw)
                bad[index] = bytes([bad.raw[index] ^ 1])
                code = lib.sig_verify(pk, pkl.value, bad, snl.value, msg, mlen)
                require(code != 0, ("forgery-accepted", index))
                invalid.append(code)
            for length in (0, snl.value // 2, snl.value - 1, snl.value + 1):
                code = lib.sig_verify(pk, pkl.value, sn, length, msg, mlen)
                require(code != 0, ("bad-length-accepted", length))
                invalid.append(code)
            changed = C.create_string_buffer(msg.raw[:mlen] + b"\x01")
            code = lib.sig_verify(pk, pkl.value, sn, snl.value, changed, mlen + 1)
            require(code != 0, "changed-message-accepted")
            invalid.append(code)
            record["sign"].append([mlen, rc, snl.value, sn.raw.hex(), ok,
                                   invalid, random_tail()])
        bad_sn = output_buffer(sizes[2])
        bad_len = U64(sizes[2])
        rc = lib.sig_sign(sk, skl.value - 1, msg, mlen, bad_sn, C.byref(bad_len))
        require(rc != 0, "short-secret-key-accepted")
        record["bad_sk"] = [rc, bad_len.value, bad_sn.raw.hex(), random_tail()]
        transcript["api"].append(record)
    return transcript


def module_checks(reference_root, optimized_root, rounds):
    for degree in (512, 1024, 2048):
        relative = Path(f"sign-34/lib/libyuanyang-{degree}.so")
        results = []
        for base in (reference_root, optimized_root):
            path = base / relative
            require(path.is_file(), ("missing-module", path))
            result = subprocess.run(
                [sys.executable, str(Path(__file__).resolve()), "--worker",
                 str(path.resolve()), "--rounds", str(rounds)],
                text=True, capture_output=True, check=True)
            results.append(json.loads(result.stdout))
        require(results[0] == results[1], ("API-byte-or-state-mismatch", degree))
        print(f"yuanyang-{degree}: API bytes, DRNG state/consumption, rejection codes match")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kernel-library", type=Path)
    parser.add_argument("--reference-root", type=Path)
    parser.add_argument("--optimized-root", type=Path)
    parser.add_argument("--rounds", type=int, default=16)
    parser.add_argument("--worker", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error("--rounds must be positive")
    if args.worker:
        print(json.dumps(api_worker(args.worker, args.rounds), sort_keys=True))
        return
    if bool(args.reference_root) != bool(args.optimized_root):
        parser.error("provide both module roots")
    if not args.kernel_library and not args.reference_root:
        parser.error("provide an already built kernel library and/or module roots")
    if args.kernel_library:
        print(f"kernel arithmetic/alias/guard checks: {kernel_checks(args.kernel_library, args.rounds)}")
    if args.reference_root:
        module_checks(args.reference_root, args.optimized_root, args.rounds)
    print("PASS")


if __name__ == "__main__":
    main()
