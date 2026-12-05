"""Independent integer WChain-V1 compression and complete bitstream hash oracle."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys
from functools import reduce
from operator import xor

MASK = (1 << 64) - 1
PI = (0x243F, 0x6A88, 0x85A3, 0x08D3, 0x1319, 0x8A2E,
      0x0370, 0x7344, 0xA409, 0x3822, 0x299F, 0x31D0,
      0x082E, 0xFA98, 0xEC4E, 0x6C89, 0x4528, 0x21E6)
ME = (0, 1, 10, 20, 25, 32, 41, 46, 50)
INDEX = ((0, 4, 8, 3, 1), (4, 8, 3, 7, 5), (8, 3, 7, 2, 0),
         (3, 7, 2, 6, 4), (7, 2, 6, 1, 8), (2, 6, 1, 5, 3),
         (6, 1, 5, 0, 7), (1, 5, 0, 4, 2), (5, 0, 4, 8, 6))
ROT = ((5, 22, 3, 28, 27), (39, 59, 45, 3, 9), (54, 6, 20, 8, 48),
       (0, 57, 55, 46, 28), (61, 38, 0, 44, 52), (29, 10, 37, 19, 7),
       (56, 5, 50, 27, 13), (40, 10, 11, 54, 14), (3, 38, 36, 17, 13))


def rot(value, count):
    return ((value << count) | (value >> ((64 - count) % 64))) & MASK if count else value


def sbox(values):
    return [values[i] ^ (values[(i + 1) % 9] | (MASK ^ values[(i + 2) % 9]))
            for i in range(9)]


def mef(first, second):
    nonlinear = sbox([rot(a, n) for a, n in zip(first, ME)])
    return [a ^ b for a, b in zip(nonlinear, second)]


def compress(state, block):
    words = [int.from_bytes(block[i:i + 8], "big") for i in range(0, 144, 8)]
    prev2, prev1 = words[:9], words[9:]
    working = list(state)
    for round_index, constant in enumerate(PI):
        inject = prev2 if round_index == 0 else prev1 if round_index == 1 else mef(prev1, prev2)
        nonlinear = sbox([working[i] ^ inject[i] ^ (constant << i) for i in range(9)])
        working = [reduce(xor, (rot(nonlinear[index], count)
                               for index, count in zip(indices, rotations)))
                   for indices, rotations in zip(INDEX, ROT)]
        if round_index >= 2:
            prev2, prev1 = prev1, inject
    final = mef(prev1, prev2)
    return [a ^ b ^ c for a, b, c in zip(working, final, state)]


def digest(message, bits):
    full, partial = divmod(bits, 8)
    blocks = [message[i:i + 144] for i in range(0, full - full % 144, 144)]
    offset = full - full % 144
    last = bytearray(144)
    last[:full - offset] = message[offset:full]
    last[full - offset] = ((message[full] & (0xFF << (8 - partial))) |
                           (0x80 >> partial)) if partial else 0x80
    blocks.append(bytes(last))
    previous2, previous1 = [0] * 9, [0] * 9
    sigma = bytes(144)
    for block in blocks:
        sigma = bytes(a ^ b for a, b in zip(sigma, block))
        value = compress(previous1, block)
        previous2, previous1 = previous1, [a ^ b for a, b in zip(value, previous2)]
    final = compress(previous1, sigma)
    return b"".join(value.to_bytes(8, "big") for value in final[:8])


def main():
    library, destination = sys.argv[1:]
    library = Path(library).resolve(strict=True)
    api = C.CDLL(str(library), mode=C.RTLD_LOCAL)
    u8 = C.c_ubyte
    api.CryptHash.argtypes = [C.c_int, C.POINTER(u8), C.c_ulonglong, C.POINTER(u8)]
    api.CryptHash.restype = C.c_int
    lengths = set(range(17))
    for center in (1152, 2304, 3456):
        lengths.update(center + d for d in (-8, -7, -3, -2, -1, 0, 1, 2, 3, 7, 8))
    records = []
    for bits in sorted(lengths):
        for pattern in range(3):
            message = bytes((i * 37 + bits + pattern * 113) % 256
                            for i in range(max(1, (bits + 7) // 8)))
            source = (u8 * len(message)).from_buffer_copy(message)
            target = (u8 * 160)(*([0xA5] * 160))
            expected = digest(message, bits)
            assert api.CryptHash(512, source, bits, target) == 0
            assert bytes(target) == expected + bytes([0xA5]) * 96, (bits, pattern)
            assert bytes(source) == message
            records.append(dict(message_bits=bits, pattern=pattern,
                                expected_digest_hex=expected.hex(), exact_equal=True))
    result = dict(status="PASS", id="hash-34", checks=len(records),
                  library=str(library), library_sha256=hashlib.sha256(library.read_bytes()).hexdigest(),
                  oracle_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope="Independent integer compression, bit padding, sigma and finalization; generated records.",
                  official_vectors=False, records=records)
    Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "id", "checks")}))


if __name__ == "__main__":
    main()
