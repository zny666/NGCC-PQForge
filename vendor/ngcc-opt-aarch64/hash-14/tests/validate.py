#!/usr/bin/env python3
"""Parent-only native build and differential validation. No timing."""
import argparse
import ctypes
import hashlib
import json
import platform
import subprocess
from pathlib import Path

MASK = (1 << 64) - 1
# Independent scalar model: expanded reference ANF, not generator factoring.
RC = (
    0xb7e151628aed2a6a, 0xaf82a3cd15dad4d7, 0x9f4546922bb529ad,
    0xfeca8c2c576ad359, 0x3dd51950aed526b1, 0x7baa32a15daa4d62,
    0xf7546542bb549ac4, 0x2ee8cb8d76a9b58b, 0x5dd1971aed536b16,
    0xbba32e35daa6d62c, 0xb7065d63b54d2c5b, 0xae4cbbcf6a9ad8b5,
    0x9cd97696d5353169, 0xf9f2ec25aa6ae2d1, 0x33a5d94354d545a1,
    0x674bb286a9aa8b42,
)
THETA = (
    (31, 1, 4, 21, 22), (19, 12, 15, 34, 13), (28, 35, 58, 9, 23),
    (55, 18, 5, 27, 44), (14, 43, 53, 20, 25),
)


def ror(word, n):
    return ((word >> n) | (word << (64-n))) & MASK


def model(state):
    a = list(state)
    for constant in RC:
        b = a[:]
        b[0] ^= constant
        for i in range(5):
            x, y, z, t, u = (b[i+5*j] for j in range(5))
            a[i] = (x & z & t) ^ (z & t & u) ^ (x & u) ^ (t & u) ^ y
            a[i+5] = (y & t & u) ^ (x & y) ^ z
            a[i+10] = (y & z) ^ t
            a[i+15] = (z & t) ^ u
            a[i+20] = (t & u) ^ x
        for i, angles in enumerate(THETA):
            words = a[i*5:i*5+5]
            p = q = 0
            for word, angle in zip(words, angles):
                p ^= word
                q ^= ror(word, 64-angle)
            for j, angle in enumerate(angles):
                b[i*5+j] = words[j] ^ ror(p, angle) ^ q
        a = [b[((i+2*j) % 5)*5 + ((3*i+3*j) % 5)]
             for i in range(5) for j in range(5)]
    return a


def check_boolean():
    for bits in range(32):
        a, b, c, d, e = ((bits >> j) & 1 for j in range(5))
        old = (
            (a & c & d) ^ (c & d & e) ^ (a & e) ^ (d & e) ^ b,
            (b & d & e) ^ (a & b) ^ c, (b & c) ^ d,
            (c & d) ^ e, (d & e) ^ a,
        )
        new = (
            b ^ (a & ((c & d) ^ e)) ^ ((d & e) & (c ^ 1)),
            c ^ (b & ((d & e) ^ a)), (b & c) ^ d,
            (c & d) ^ e, (d & e) ^ a,
        )
        if old != new:
            raise AssertionError(("boolean identity", bits, old, new))


def pointer(buffer, offset):
    return ctypes.cast(ctypes.byref(buffer, offset), ctypes.c_void_p)


def build(root, source, output, cc):
    suffix = ".dylib" if platform.system() == "Darwin" else ".so"
    target = output.with_suffix(suffix)
    flags = ["-dynamiclib"] if suffix == ".dylib" else ["-shared", "-fPIC"]
    subprocess.run([cc, "-O3", "-march=armv8.2-a+sha3", *flags,
                    str(source), str(root / "asm/permutation.S"),
                    str(Path(__file__).resolve().parent / "abi.S"),
                    "-o", str(target)], check=True)
    return ctypes.CDLL(str(target))


def check_permutation(library, samples):
    f = library.pqf_f1600
    f.argtypes = [ctypes.c_void_p]
    f.restype = None
    abi = library.pqf_test_preserved
    abi.argtypes = [ctypes.c_void_p]
    abi.restype = ctypes.c_uint64
    probe = (ctypes.c_uint64*25)(*range(25))
    if abi(probe) != 0 or list(probe) != model(range(25)):
        raise AssertionError("d8-d15 preservation / ABI probe result")
    vectors = [[0]*25, [MASK]*25,
               [0xaaaaaaaaaaaaaaaa]*25, [0x5555555555555555]*25]
    for bit in range(1600):
        state = [0]*25
        state[bit//64] = 1 << (bit % 64)
        vectors.append(state)
    for sample in range(samples):
        vectors.append([
            int.from_bytes(hashlib.sha256(f"{sample}:{word}".encode()).digest()[:8],
                           "little")
            for word in range(25)
        ])
    for index, state in enumerate(vectors):
        guarded = (ctypes.c_uint64 * 27)(MASK, *state, MASK)
        expected = model(state)
        for repetition in range(3):
            f(pointer(guarded, 8))
            if list(guarded)[1:26] != expected or guarded[0] != MASK or guarded[26] != MASK:
                raise AssertionError(("permutation", index, repetition))
            expected = model(expected)
    return len(vectors)*3


def lengths(rate, final_rate):
    values = set(range(65))
    for boundary in (rate, rate*2, rate*3, final_rate, final_rate*2, 1088):
        values.update(max(0, boundary+delta) for delta in (-65, -8, -1, 0, 1, 7, 8, 63, 64))
    values.update((8192, 32768))
    return sorted(values)


def check_hash(current, frozen, symbol, in_lengths, out_lengths, xof):
    functions = [getattr(lib, symbol) for lib in (current, frozen)]
    for f in functions:
        f.argtypes = ([ctypes.c_void_p, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_uint64]
                      if xof else [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint64])
        f.restype = None
    count = 0
    for inbits in in_lengths:
        insize = (inbits+7)//8
        for outbits in out_lengths:
            outsize = (outbits+7)//8
            # Include exact alias, output-inside-input, and input-inside-output.
            for inoffset, outoffset in ((32, insize+64), (32, 32), (32, 33), (33, 32)):
                size = max(inoffset+insize, outoffset+outsize)+32
                initial = bytearray([0xa5]*size)
                for j in range(insize):
                    initial[inoffset+j] = (j*37 + inbits*13) & 255
                buffers = [(ctypes.c_ubyte*size).from_buffer_copy(initial) for _ in range(2)]
                for f, buf in zip(functions, buffers):
                    args = [pointer(buf, outoffset)]
                    if xof:
                        args.append(outbits)
                    args += [pointer(buf, inoffset), inbits]
                    f(*args)
                if bytes(buffers[0]) != bytes(buffers[1]):
                    raise AssertionError((symbol, inbits, outbits, inoffset, outoffset))
                outside = bytes(buffers[0])[:outoffset] + bytes(buffers[0])[outoffset+outsize:]
                original = bytes(initial[:outoffset] + initial[outoffset+outsize:])
                if outside != original:
                    raise AssertionError(("output bounds", symbol, inbits, outbits))
                count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-build-and-run", action="store_true", required=True)
    parser.add_argument("--frozen", required=True, type=Path,
                        help="frozen candidate overlay directory, not its parent")
    parser.add_argument("--work-dir", required=True, type=Path)
    parser.add_argument("--cc", default="cc")
    parser.add_argument("--samples", type=int, default=256)
    args = parser.parse_args()
    if platform.machine().lower() not in ("arm64", "aarch64"):
        raise SystemExit("native AArch64 required; no emulation fallback")
    root = Path(__file__).resolve().parents[1]
    args.frozen = args.frozen.resolve()
    args.work_dir = args.work_dir.resolve()
    if args.work_dir == root or root in args.work_dir.parents:
        raise SystemExit("work-dir must be outside candidate source")
    args.work_dir.mkdir(parents=True, exist_ok=True)
    current_meta = json.loads((root / "implementation.json").read_text())
    frozen_meta = json.loads((args.frozen / "implementation.json").read_text())
    if current_meta != frozen_meta:
        raise SystemExit("frozen overlay metadata differs")
    check_boolean()
    report = {"id": current_meta["id"], "boolean_cases": 32, "parameters": {},
              "source_sha256": {}, "status": "running"}
    for path in (root / "asm/permutation.S", args.frozen / "asm/permutation.S"):
        report["source_sha256"][str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()
    for parameter, override in current_meta["overrides"].items():
        relative = next(iter(override["replace"].values()))
        source = root / relative
        oldsource = args.frozen / relative
        if source.read_bytes() != oldsource.read_bytes():
            raise SystemExit(f"glue changed: {parameter}")
        current = build(root, source, args.work_dir / f"{parameter}-current", args.cc)
        frozen = build(args.frozen, oldsource, args.work_dir / f"{parameter}-frozen", args.cc)
        if not report.get("permutation_calls"):
            report["permutation_calls"] = check_permutation(current, args.samples)
            report["frozen_permutation_calls"] = check_permutation(frozen, args.samples)
        symbol = source.stem
        xof = symbol.endswith("_xof")
        if current_meta["id"] == "hash-14":
            capacity = 512 if xof else int(symbol.rsplit("_", 1)[1])
            rate, final_rate = 1536-capacity, 512
        else:
            capacity = 1024 if xof else int(symbol.rsplit("_", 1)[1])+64
            rate, final_rate = 1600-capacity, 1600-capacity
        out_lengths = ([0, 1, 7, 8, 9, 63, 64, 65, 255, 256, 257,
                        511, 512, 513, 1023, 1024, 1025, 1087, 1088, 1089,
                        2047, 2048, 2049, 2176, 2177, 4097]
                       if xof else [int(symbol.rsplit("_", 1)[1])])
        report["parameters"][parameter] = check_hash(
            current, frozen, symbol, lengths(rate, final_rate), out_lengths, xof)
    report["status"] = "passed"
    (args.work_dir / "differential.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
