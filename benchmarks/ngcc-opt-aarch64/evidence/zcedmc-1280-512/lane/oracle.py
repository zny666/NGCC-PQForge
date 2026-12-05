"""Independent array-index arithmetic and bit-list EDMC model."""
import ctypes as C
import hashlib
import json
import random
from pathlib import Path
import sys

LANE = Path(__file__).resolve().parent
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r05")
from parent_hash_api import API, Guard
from lane import library

MASK = (1 << 64) - 1
RC = (0x58, 0x38, 0x3c0, 0xd0, 0x120, 0x14, 0x60, 0x2c, 0x380, 0xf0, 0x1a0, 0x12)


def rot(value, shift):
    return ((value << shift) | (value >> (64 - shift))) & MASK


def rho(a):
    return [a[x] for x in range(4)] + [
        rot(a[y * 4 + (x + (0, -1, 1, 0, 2)[y]) % 4], (0, 5, 24, 1, 3)[y])
        for y in range(1, 5) for x in range(4)]


def permutation(a, nr):
    a = list(a)
    for rc in RC[12 - min(nr, 12):]:
        a[0] ^= rc
        a = [a[y * 4 + x] ^ ((~a[((y + 1) % 5) * 4 + x] & MASK) &
             a[((y + 2) % 5) * 4 + x]) for y in range(5) for x in range(4)]
        a = rho(a)
        parities = [a[x] ^ a[4 + x] ^ a[8 + x] ^ a[12 + x] ^ a[16 + x] for x in range(4)]
        a = [value ^ rot(parities[(i - 1) % 4], 5) ^ rot(parities[(i - 1) % 4], 14)
             for i, value in enumerate(a)]
        a = rho(a)
    return a


def pack(a):
    return b"".join(v.to_bytes(8, "little") for v in a)


def unpack(data):
    return [int.from_bytes(data[i:i + 8], "little") for i in range(0, 160, 8)]


def hash_model(message, bits, outbits):
    rate = 1280 - outbits - 64
    bitstream = [(message[i // 8] >> (7 - i % 8)) & 1 for i in range(bits)]
    bitstream += [0, 1, 1]
    bitstream += [0] * ((-len(bitstream) - 1) % rate) + [1]
    state = [0] * 20
    for start in range(0, len(bitstream), rate):
        block = bytearray(160)
        for i, bit in enumerate(bitstream[start:start + rate]):
            block[i // 8] |= bit << (7 - i % 8)
        old = [a ^ b for a, b in zip(state, unpack(block))]
        state = permutation(old, 6)
        raw, prior = bytearray(pack(state)), pack(old)
        for i in range(rate // 8, 160):
            raw[i] ^= prior[i]
        state = permutation(unpack(raw), 6)
    result = b""
    while len(result) < outbits // 8:
        result += pack(state)[:min(rate // 8, outbits // 8 - len(result))]
        if len(result) < outbits // 8:
            state = permutation(state, 12)
    return result


apis = [API(library(side)) for side in ("installed", "candidate")]
for api in apis:
    for name in ("ZuD1280_plain_Permute_Nrounds", "ZuD1280_plain_Permute_6rounds", "ZuD1280_plain_Permute_12rounds"):
        fn = getattr(api.lib, name)
        fn.argtypes = [C.c_void_p, C.c_uint] if name.endswith("Nrounds") else [C.c_void_p]
        fn.restype = None
rng = random.Random(0xED512)
patterns = [[0] * 20, [MASK] * 20, list(range(20))]
patterns += [[1 << (i % 64) if lane == i // 64 else 0 for lane in range(20)] for i in range(1280)]
patterns += [[rng.getrandbits(64) for _ in range(20)] for _ in range(100)]
records = []
for index, state in enumerate(patterns):
    rounds = range(16) if index < 3 or index >= 1283 else (1, 6, 12)
    for nr in rounds:
        expected = pack(permutation(state, nr))
        for api in apis:
            guarded = Guard(160, pack(state), offset=0)
            api.lib.ZuD1280_plain_Permute_Nrounds(guarded.pointer, nr)
            assert guarded.bytes() == expected, (index, nr)
        if nr in (6, 12):
            for api in apis:
                guarded = Guard(160, pack(state))
                getattr(api.lib, f"ZuD1280_plain_Permute_{nr}rounds")(guarded.pointer)
                assert guarded.bytes() == expected
        records.append({"case": index, "rounds": nr, "sha256": hashlib.sha256(expected).hexdigest()})
lengths = set(range(17))
for rate in (704, 448, 192):
    for center in (rate, rate * 2, rate * 3):
        lengths.update(center + d for d in (-8, -7, -3, -2, -1, 0, 1, 2, 3, 7, 8))
full = []
for bits in sorted(lengths):
    message = bytes((i * 37 + bits) % 256 for i in range(max(1, (bits + 7) // 8)))
    for outbits in (512, 768, 1024):
        expected = hash_model(message, bits, outbits)
        for api in apis:
            status, observed, drng = api.call(message, bits, outbits, bits % 8)
            assert status == 0 and observed[:len(expected)] == expected
            assert observed[len(expected):] == b"\xA5" * (256 - len(expected))
        full.append({"message_bits": bits, "output_bits": outbits, "digest_hex": expected.hex()})
result = {"schema": 1, "status": "PASS", "id": "hash-32", "parameter": "ZC-EDMC-1280-512",
    "independent_permutation_cases": len(records), "independent_complete_hash_cases": len(full),
    "round_constants": list(RC), "rounds": list(range(16)), "permutation_records": records,
    "complete_hash_records": full, "scope": "Independent array-index rounds and MSB-first bit-list padding; actual EDMC capacity-only feedforward, 6+6 absorption and 12-round squeezing."}
(LANE / "arithmetic-oracle.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("status", "independent_permutation_cases", "independent_complete_hash_cases")}))
