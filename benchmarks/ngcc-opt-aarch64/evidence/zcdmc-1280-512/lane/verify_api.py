"""Independent arithmetic and complete supported API parity, with full allocations."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import struct
import sys

LANE = Path(__file__).resolve().parent
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r05")
from parent_hash_api import API, Guard
sys.path.insert(0, str(LANE))
from lane import library, sha, write

MASK = (1 << 64) - 1
CONSTANTS = [0x58, 0x38, 0x3c0, 0xd0, 0x120, 0x14, 0x60, 0x2c, 0x380, 0xf0, 0x1a0, 0x12]


def rotate(value, count):
    return ((value << count) | (value >> (64 - count))) & MASK


def permutation(words, rounds=12):
    a = list(words)
    for rc in CONSTANTS[12-min(rounds, 12):]:
        a[0] ^= rc
        old = a[:]
        for y in range(5):
            for x in range(4):
                a[y*4+x] = old[y*4+x] ^ ((MASK ^ old[((y+1)%5)*4+x]) & old[((y+2)%5)*4+x])
        for step in range(2):
            old = a[:]
            shifts = [0, -1, 1, 0, 2]
            rotations = [0, 5, 24, 1, 3]
            for y in range(1, 5):
                for x in range(4):
                    a[y*4+x] = rotate(old[y*4+(x+shifts[y])%4], rotations[y])
            if step == 0:
                p = [a[x] ^ a[x+4] ^ a[x+8] ^ a[x+12] ^ a[x+16] for x in range(4)]
                e = [rotate(p[(x-1)%4], 5) ^ rotate(p[(x-1)%4], 14) for x in range(4)]
                a = [v ^ e[i%4] for i, v in enumerate(a)]
    return a


def hash_oracle(message, bits, output_bits):
    rate = 1280-output_bits-64
    state = bytearray(160)
    state[-1] = {512: 1, 768: 2, 1024: 4}[output_bits]
    stream = [(message[i//8] >> (7-i%8)) & 1 for i in range(bits)] + [0, 1, 1]
    stream += [0] * ((rate-1-len(stream)) % rate) + [1]
    for start in range(0, len(stream), rate):
        block = bytearray(rate//8)
        for i, bit in enumerate(stream[start:start+rate]):
            block[i//8] |= bit << (7-i%8)
        for i, byte in enumerate(block):
            state[i] ^= byte
        old = state[:]
        state = bytearray(struct.pack("<20Q", *permutation(struct.unpack("<20Q", state))))
        for i in range(rate//8, 160):
            state[i] ^= old[i]
    output = bytearray()
    while len(output) < output_bits//8:
        output += state[:8]
        if len(output) < output_bits//8:
            state = bytearray(struct.pack("<20Q", *permutation(struct.unpack("<20Q", state))))
    return bytes(output)


apis = [API(library(side)) for side in ("installed", "candidate")]
records = []
lengths = set(range(17))
for rate in (704, 448, 192):
    for multiple in (1, 2, 3):
        lengths.update(rate*multiple+d for d in (-8, -7, -4, -3, -2, -1, 0, 1, 2, 7, 8))
outputs = (1, 7, 8, 504, 511, 512, 513, 768, 1024, 1032)
oracle_count = 0
for pattern in range(2):
    for bits in sorted(lengths):
        message = bytes((i*37+bits+pattern*113)%256 for i in range(max(1, (bits+7)//8)))
        for outbits in outputs:
            offset = (0, 1, 3, 7)[(bits+outbits+pattern)%4]
            observed = [api.call(message, bits, outbits, offset) for api in apis]
            assert observed[0] == observed[1], (bits, outbits, pattern)
            status, digest, drng = observed[0]
            size = outbits//8 if outbits in (512, 768, 1024) else 0
            assert status == (0 if size else 1)
            assert digest[size:] == b"\xa5"*(256-size)
            if size:
                assert digest[:size] == hash_oracle(message, bits, outbits), (bits, outbits, pattern)
                oracle_count += 1
            records.append({"message_bits": bits, "output_bits": outbits, "offset": offset,
                "pattern": pattern, "return_code": status, "full_output_hex": digest.hex(),
                "post_drng_hex": drng.hex()})

# A separate arithmetic ABI library exposes the original narrow API without
# relying on the uniform module's export policy.
permutation_cases = 0
rng = random.Random(0x31d)
for side in ("installed", "candidate"):
    lib = C.CDLL(str(LANE / ("arithmetic-" + side + ".dylib")))
    fn = lib.ZuD1280_plain_Permute_Nrounds
    fn.argtypes = [C.POINTER(C.c_uint64), C.c_uint]
    fn.restype = None
    for case in range(100):
        words = [rng.getrandbits(64) for _ in range(20)] if case else [0]*20
        for rounds in range(14):
            storage = (C.c_uint64 * 24)(MASK, MASK, *words, MASK, MASK)
            ptr = C.cast(C.byref(storage, 16), C.POINTER(C.c_uint64))
            fn(ptr, rounds)
            assert list(storage)[2:22] == permutation(words, rounds), (side, case, rounds)
            assert list(storage)[:2] == list(storage)[22:] == [MASK, MASK]
            permutation_cases += 1

kat = {}
for left in sorted((LANE / "kat-installed").glob("*.txt")):
    right = LANE / "kat-candidate" / left.name
    assert left.read_bytes() == right.read_bytes()
    count = sum(line.startswith("Msg_Len = ") for line in left.read_text().splitlines())
    kat[left.name] = {"records": count, "sha256": sha(left), "exact_equal": True}
assert any(item["records"] >= 100 for item in kat.values())
write(LANE / "kat-parity.json", {"schema": 1, "status": "PASS", "files": kat,
    "official_vectors_checked": False, "note": "Generated complete file parity only; generator NOKAT exit 2 is retained."})
write(LANE / "api-oracle.json", {"schema": 1, "status": "PASS", "paired_exact_checks": len(records),
    "independent_complete_hash_cases": oracle_count, "independent_permutation_cases": permutation_cases,
    "input_lengths_bits": sorted(lengths), "requested_output_bits": outputs, "records": records,
    "scope": "Full allocation guards, input immutability, actual return codes, supported digest capacities and eight-byte squeeze; exact post-operation DRNG."})
print(json.dumps({"status": "PASS", "api_pairs": len(records), "hash_oracle": oracle_count,
    "permutation_cases": permutation_cases, "kat_files": kat}))
