"""Deferred native tests: independent bit-polynomial oracle, API, ABI, pages.

This file never compiles anything. The parent supplies already-built libraries.
"""
import argparse
import ctypes as C
import hashlib
import json
import os
from pathlib import Path
import random
import sys

MASK = (1 << 64) - 1
SEED = 0xD0E70802
# Monomials in the five Boolean input coordinates; () is the constant 1.
# This truth-table construction is independent of the assembly's temporaries.
MONOMIALS = (
    ((), (0,), (4,), (2,), (3, 4), (2, 4), (2, 3), (1, 4), (1, 2), (0, 1)),
    ((), (3,), (2,), (0,), (2, 4), (2, 3), (1, 3), (1, 2), (0, 2)),
    ((2,), (0,), (3, 4), (2, 4), (1, 4), (1, 3), (1, 2), (0, 4),
     (0, 2), (0, 1)),
    ((), (4,), (3,), (1,), (0,), (1, 2), (0, 3), (0, 2), (0, 1)),
    ((1,), (0,), (4,), (2,), (1, 4), (1, 3), (1, 2), (0, 4), (0, 1)),
)


def boolean_sbox(value):
    result = 0
    for coordinate, terms in enumerate(MONOMIALS):
        bit = 0
        for term in terms:
            product = 1
            for index in term:
                product &= (value >> index) & 1
            bit ^= product
        result |= bit << coordinate
    return result


TABLE = tuple(boolean_sbox(value) for value in range(32))


def rotate(value, count):
    count &= 63
    return ((value << count) | (value >> ((64 - count) & 63))) & MASK


def round_oracle(words, constant):
    substituted = [0] * len(words)
    for column in range(len(words) // 5):
        for bit in range(64):
            value = sum(((words[5 * column + j] >> bit) & 1) << j
                        for j in range(5))
            value = TABLE[value]
            for j in range(5):
                substituted[5 * column + j] |= ((value >> j) & 1) << bit
    taps = ((0, 3, 4, 5, 7, 8, 13) if len(words) == 15 else
            (0, 3, 10, 13, 14, 15, 16, 18, 21, 26, 28))
    mixed = []
    for index in range(len(words)):
        value = 0
        for tap in taps:
            value ^= substituted[(index + tap) % len(words)]
        if index == 0:
            value ^= constant
        mixed.append(rotate(value, index) ^ rotate(value, index + 21) ^
                     rotate(value, index + 43))
    return mixed


def decode(data):
    return [int.from_bytes(data[i:i + 8], "little") for i in range(0, len(data), 8)]


def encode(words):
    return b"".join(word.to_bytes(8, "little") for word in words)


def memory_oracle(image, start, constants, size, rounds):
    image = bytearray(image)
    words = decode(image[start:start + size])
    for index in range(rounds):
        rc = int.from_bytes(image[constants + 8 * index:constants + 8 * index + 8],
                            "little")
        words = round_oracle(words, rc)
        image[start:start + size] = encode(words)
    return bytes(image)


def bind(lib, name, args, result=None):
    function = getattr(lib, name)
    function.argtypes = args
    function.restype = result
    return function


def primitive_tests(lib, abi, rng):
    counts = {"kernel": 0, "alias": 0, "abi": 0, "split": 0}
    for size, limit in ((120, 12), (240, 18)):
        fn = bind(lib, f"pqf_duet{size * 8}", [C.c_void_p, C.c_void_p, C.c_uint])
        controls = list(range(limit + 1)) + [19, 24, 31, 37]
        for offset in range(16):
            for rc_offset in range(16):
                for rounds in controls:
                    image = bytearray(rng.randbytes(2048))
                    start, constants = 128 + offset, 1024 + rc_offset
                    if rc_offset < 4:
                        patterns = (0, MASK, 0xAAAAAAAAAAAAAAAA, 0x5555555555555555)
                        image[start:start + size] = encode([patterns[rc_offset]] * (size // 8))
                    expected = memory_oracle(image, start, constants, size, rounds)
                    actual = (C.c_ubyte * len(image)).from_buffer_copy(image)
                    address = C.addressof(actual)
                    # Zero rounds also requires no read of an invalid constant pointer.
                    cp = address + constants if rounds else 0
                    assert abi(C.cast(fn, C.c_void_p), address + start, cp, rounds) == 0
                    assert bytes(actual) == expected, ("primitive", size, offset, rc_offset, rounds)
                    counts["kernel"] += 1
                    counts["abi"] += 1
                    if 0 < rounds <= limit:
                        # Splitting every valid round count at every boundary checks partial calls.
                        for split in range(rounds + 1):
                            split_image = (C.c_ubyte * len(image)).from_buffer_copy(image)
                            base = C.addressof(split_image)
                            fn(base + start, base + constants, split)
                            fn(base + start, base + constants + split * 8, rounds - split)
                            assert bytes(split_image) == expected, ("split", size, rounds, split)
                            counts["split"] += 1
            # Aliased constants can lie before, inside or after state, including byte overlap.
            for delta in (-144, -8, -1, 0, 1, 7, 8, size - 8, size - 1, size, size + 1):
                for rounds in controls:
                    image = rng.randbytes(2048)
                    start, constants = 512 + offset, 512 + offset + delta
                    expected = memory_oracle(image, start, constants, size, rounds)
                    actual = (C.c_ubyte * len(image)).from_buffer_copy(image)
                    base = C.addressof(actual)
                    assert abi(C.cast(fn, C.c_void_p), base + start, base + constants, rounds) == 0
                    assert bytes(actual) == expected, ("alias", size, offset, delta, rounds)
                    counts["alias"] += 1
                    counts["abi"] += 1
        fn(None, None, 0)
        assert abi(C.cast(fn, C.c_void_p), None, None, 0) == 0
    return counts


class Pages:
    def __init__(self):
        self.lib = C.CDLL(None, use_errno=True)
        self.size = os.sysconf("SC_PAGE_SIZE")
        self.mmap = bind(self.lib, "mmap",
                         [C.c_void_p, C.c_size_t, C.c_int, C.c_int, C.c_int, C.c_long],
                         C.c_void_p)
        self.protect = bind(self.lib, "mprotect", [C.c_void_p, C.c_size_t, C.c_int], C.c_int)
        self.unmap = bind(self.lib, "munmap", [C.c_void_p, C.c_size_t], C.c_int)
        self.base = self.mmap(None, self.size * 3, 0,
                              2 | (0x1000 if sys.platform == "darwin" else 0x20), -1, 0)
        assert self.base not in (None, C.c_void_p(-1).value), C.get_errno()
        assert self.protect(self.base + self.size, self.size, 3) == 0

    def close(self):
        assert self.unmap(self.base, self.size * 3) == 0


def page_tests(lib, abi, rng):
    count = 0
    for size, limit in ((120, 12), (240, 18)):
        fn = bind(lib, f"pqf_duet{size * 8}", [C.c_void_p, C.c_void_p, C.c_uint])
        for offset in range(16):
            for end in (False, True):
                for rounds in range(limit + 1):
                    state, rc = Pages(), Pages()
                    try:
                        sp = (state.base + state.size * 2 - size - offset if end else
                              state.base + state.size + offset)
                        cp = (rc.base + rc.size * 2 - rounds * 8 - offset if end else
                              rc.base + rc.size + offset)
                        image = rng.randbytes(size)
                        constants = rng.randbytes(rounds * 8)
                        C.memmove(sp, image, size)
                        C.memmove(cp, constants, len(constants))
                        original_page = C.string_at(state.base + state.size, state.size)
                        # Even a zero-round call receives a PROT_NONE constants address.
                        assert rc.protect(rc.base + rc.size, rc.size, 1) == 0
                        words = decode(image)
                        for constant in decode(constants):
                            words = round_oracle(words, constant)
                        assert abi(C.cast(fn, C.c_void_p), sp,
                                   cp if rounds else rc.base, rounds) == 0
                        assert C.string_at(sp, size) == encode(words)
                        position = sp - state.base - state.size
                        expected_page = (original_page[:position] + encode(words) +
                                         original_page[position + size:])
                        assert C.string_at(state.base + state.size, state.size) == expected_page
                        assert C.string_at(cp, len(constants)) == constants
                        count += 1
                    finally:
                        state.close()
                        rc.close()
        # Both pointers inaccessible for the zero-round no-op.
        pages = Pages()
        try:
            assert abi(C.cast(fn, C.c_void_p), pages.base, pages.base, 0) == 0
        finally:
            pages.close()
    return count


def guarded(data, offset):
    raw = b"\xA5" * (32 + offset) + data + b"\x5A" * 32
    buf = (C.c_ubyte * len(raw)).from_buffer_copy(raw)
    return buf, C.addressof(buf) + 32 + offset


def api_tests(baseline, optimized, rng):
    count = 0
    for label, rate in (("Duet-512", 48), ("Duet-768", 136), ("Duet-1024", 96)):
        libraries = [C.CDLL(str(root / "hash-08/lib" / f"lib{label}.so"))
                     for root in (baseline, optimized)]
        fns = [bind(lib, "CryptHash", [C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p],
                    C.c_int) for lib in libraries]
        lengths = set(range(33)) | {448, 1016, 2040, 8192, 32768}
        for boundary in (rate, 2 * rate, 3 * rate):
            lengths.update(range(boundary * 8 - 9, boundary * 8 + 10))
        outputs = (1, 7, 8, 255, 256, 257, 511, 512, 513, 767, 768, 769,
                   1023, 1024, 1025, 2048)
        for bits in sorted(lengths):
            data = rng.randbytes((bits + 7) // 8)
            for offset in range(16):
                for outbits in outputs:
                    n = (outbits + 7) // 8
                    results = []
                    for fn in fns:
                        inp, ip = guarded(data, offset)
                        original = bytes(inp)
                        out, op = guarded(b"\x6D" * n, 15 - offset)
                        rc = fn(outbits, ip, bits, op)
                        assert bytes(inp) == original, ("API input", label)
                        assert bytes(out)[:47 - offset] == b"\xA5" * (47 - offset)
                        assert bytes(out)[47 - offset + n:] == b"\x5A" * 32
                        results.append((rc, bytes(out)))
                    assert results[0] == results[1], ("API", label, bits, outbits, offset)
                    count += 1
        # Equal and partially overlapping input/output, with enough room for XOF output.
        for bits in (0, 1, 7, 8, 448, rate * 8, rate * 8 + 1, 2 * rate * 8 + 7):
            for offset in range(16):
                for delta in (-15, -1, 0, 1, 7, 15):
                    for outbits in (256, 512, 768, 1024, 2048):
                        image = rng.randbytes(2048)
                        results = []
                        for fn in fns:
                            buf = (C.c_ubyte * len(image)).from_buffer_copy(image)
                            start, output = 512 + offset, 512 + offset + delta
                            rc = fn(outbits, C.addressof(buf) + start, bits,
                                    C.addressof(buf) + output)
                            n = (outbits + 7) // 8
                            assert bytes(buf)[:output] == image[:output]
                            assert bytes(buf)[output + n:] == image[output + n:]
                            results.append((rc, bytes(buf)))
                        assert results[0] == results[1], ("API alias", label, bits, delta, outbits)
                        count += 1
    return count


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-tests", action="store_true")
    parser.add_argument("--kernel-library", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--optimized", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.release_tests:
        parser.error("parent release required; STRICT STATIC preparation must not run this file")
    assert not args.output.exists(), "fresh receipt required"
    rng = random.Random(SEED)
    lib = C.CDLL(str(args.kernel_library.resolve()))
    abi = bind(lib, "pqf_duet_check_abi",
               [C.c_void_p, C.c_void_p, C.c_void_p, C.c_uint], C.c_int)
    counts = primitive_tests(lib, abi, rng)
    counts["pages"] = page_tests(lib, abi, rng)
    counts["api"] = api_tests(args.baseline, args.optimized, rng)
    paths = [Path(__file__), Path(__file__).with_name("abi.S"),
             Path(__file__).parents[1] / "asm/duet.S", args.kernel_library]
    for root in (args.baseline, args.optimized):
        paths.extend(root / "hash-08/lib" / f"libDuet-{bits}.so"
                     for bits in (512, 768, 1024))
    receipt = {"status": "pass", "seed": SEED, "counts": counts,
               "oracle": "independent per-bit Boolean truth table, cyclic XOR taps, rotations",
               "inputs_sha256": {str(path): sha(path) for path in paths}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
