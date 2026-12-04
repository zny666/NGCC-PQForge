#!/usr/bin/env python3
"""Compare the permutation with an independent model on arbitrary states/RCs."""
import argparse
import ctypes
import json
from pathlib import Path
import random

MASK = (1 << 64) - 1
SIGMA = list(range(32))
for cycle in ([0, 22, 17, 16, 6, 1], [2, 29, 28, 18, 13, 12], [3, 19],
              [4, 26, 21, 20, 10, 5], [7, 23], [8, 30, 25, 24, 14, 9],
              [11, 27], [15, 31]):
    for index, target in enumerate(cycle):
        SIGMA[target] = cycle[(index + 1) % len(cycle)]


def rotate(value, count):
    return ((value << count) | (value >> (64 - count))) & MASK


def model(state, rc0, rc1):
    state = list(state)
    for round_index in range(16):
        for column in range(8):
            a, b, c, d = state[column * 4:column * 4 + 4]
            r0, r1, r2, r3, r4, r5 = (
                (36, 54, 45, 44, 18, 9) if column < 4 else
                (56, 46, 54, 34, 19, 51))
            rc = (rc0 if column < 4 else rc1)[round_index]
            a = (a + b) & MASK
            d = rotate(d ^ a, r0)
            a = rotate(a, r4) ^ rc
            c = (c + d) & MASK
            b = rotate(b ^ c, r1)
            c = rotate(c, r5)
            a = (a + b) & MASK
            d = rotate(d ^ a, r2)
            c = (c + d) & MASK
            b = rotate(b ^ c, r3)
            state[column * 4:column * 4 + 4] = [a, b, c, d]
        state = [state[index] for index in SIGMA]
        for column in range(8):
            offset = column * 4
            a, b, c, d = state[offset:offset + 4]
            parity = a ^ b ^ c ^ d
            state[offset:offset + 4] = [word ^ parity for word in (a, b, c, d)]
        state = [state[index] for index in SIGMA]
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--optimized", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rng = random.Random(0xE1E09)
    cases = [[0] * 32, [MASK] * 32, list(range(32))]
    cases += [[1 << bit if word == bit % 32 else 0 for word in range(32)]
              for bit in range(64)]
    cases += [[rng.getrandbits(64) for _ in range(32)] for _ in range(128)]
    reports = []
    for path in sorted((args.optimized / "hash-09/lib").glob("*.so")):
        function = ctypes.CDLL(str(path)).pqf_eijen
        function.argtypes = [ctypes.c_void_p] * 3
        function.restype = None
        for index, words in enumerate(cases):
            rc0 = [rng.getrandbits(64) for _ in range(16)]
            rc1 = [rng.getrandbits(64) for _ in range(16)]
            constants0 = (ctypes.c_uint64 * 16)(*rc0)
            constants1 = (ctypes.c_uint64 * 16)(*rc1)
            offset = index % 16 + 16
            image = b"\xa5" * offset + bytes(256) + b"\x5a" * 16
            state = ctypes.create_string_buffer(image)
            ctypes.memmove(ctypes.byref(state, offset),
                           (ctypes.c_uint64 * 32)(*words), 256)
            function(ctypes.byref(state, offset), constants0, constants1)
            actual = list((ctypes.c_uint64 * 32).from_buffer_copy(state.raw[offset:offset + 256]))
            assert actual == model(words, rc0, rc1), (path.name, index)
            assert state.raw[:offset] == b"\xa5" * offset
            assert state.raw[offset + 256:-1] == b"\x5a" * 16
            assert list(constants0) == rc0 and list(constants1) == rc1
        reports.append({"parameter": path.stem, "cases": len(cases), "status": "pass"})
    assert len(reports) == 5, "expected all five Eijen parameter modules"
    args.output.write_text(json.dumps({"status": "pass", "seed": 0xE1E09,
                                      "results": reports}, indent=2) + "\n")
    print(json.dumps(reports), flush=True)


if __name__ == "__main__":
    main()
