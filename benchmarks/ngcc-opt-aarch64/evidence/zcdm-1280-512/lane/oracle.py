"""Independent matrix/bit-stream oracle, not extracted from submitted C."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
from lane import lib

L = Path(__file__).resolve().parent
MASK = (1 << 64) - 1
RC = (0x58, 0x38, 0x3c0, 0xd0, 0x120, 0x14, 0x60, 0x2c, 0x380, 0xf0, 0x1a0, 0x12)


def rotate(value, amount):
    return ((value << amount) | (value >> (64 - amount))) & MASK


def permutation(lanes, rounds=12):
    a = [lanes[4*y:4*y+4] for y in range(5)]
    for constant in RC[12-min(rounds, 12):]:
        a[0][0] ^= constant
        a = [[a[y][x] ^ ((MASK ^ a[(y+1)%5][x]) & a[(y+2)%5][x])
              for x in range(4)] for y in range(5)]
        for stage in range(2):
            a = [a[0], [rotate(a[1][(x-1)%4], 5) for x in range(4)],
                 [rotate(a[2][(x+1)%4], 24) for x in range(4)],
                 [rotate(v, 1) for v in a[3]],
                 [rotate(a[4][(x+2)%4], 3) for x in range(4)]]
            if stage == 0:
                parity = [a[0][x] ^ a[1][x] ^ a[2][x] ^ a[3][x] ^ a[4][x] for x in range(4)]
                a = [[v ^ rotate(parity[(x-1)%4], 5) ^ rotate(parity[(x-1)%4], 14)
                      for x, v in enumerate(row)] for row in a]
    return [v for row in a for v in row]


def hash_oracle(message, bits, outbits):
    rate = 1280 - outbits - 64
    stream = [(message[i//8] >> (7-i%8)) & 1 for i in range(bits)]
    stream += [0, 1, 1]
    stream += [0] * ((rate-1-len(stream)) % rate) + [1]
    state = [0]*20
    for start in range(0, len(stream), rate):
        block = bytearray(160)
        for i, bit in enumerate(stream[start:start+rate]):
            block[i//8] |= bit << (7-i%8)
        before = [v ^ int.from_bytes(block[8*i:8*i+8], "little") for i, v in enumerate(state)]
        state = [v ^ w for v, w in zip(permutation(before), before)]
    output = bytearray()
    while len(output) < outbits//8:
        encoded = b"".join(v.to_bytes(8, "little") for v in state)
        output.extend(encoded[:min(rate//8, outbits//8-len(output))])
        if len(output) < outbits//8:
            state = permutation(state)
    return bytes(output)


rng = random.Random(0x5a43444d)
libraries = [C.CDLL(str(lib(side)), mode=C.RTLD_LOCAL) for side in ("installed", "candidate")]
for dll in libraries:
    dll.ZuD1280_plain_Permute_12rounds.argtypes = [C.POINTER(C.c_uint64)]
    dll.ZuD1280_plain_Permute_12rounds.restype = None
    dll.ZuD1280_plain_Permute_Nrounds.argtypes = [C.POINTER(C.c_uint64), C.c_uint]
    dll.ZuD1280_plain_Permute_Nrounds.restype = None
    dll.CryptHash.argtypes = [C.c_int, C.POINTER(C.c_ubyte), C.c_ulonglong, C.POINTER(C.c_ubyte)]
    dll.CryptHash.restype = C.c_int
cases = [[0]*20, [MASK]*20] + [[(1 << bit) if i == lane else 0 for i in range(20)]
        for lane in range(20) for bit in range(64)]
cases += [[rng.getrandbits(64) for _ in range(20)] for _ in range(1000)]
transcript = hashlib.sha256()
for values in cases:
    expected = permutation(values)
    for dll in libraries:
        state = (C.c_uint64*20)(*values)
        dll.ZuD1280_plain_Permute_12rounds(state)
        assert list(state) == expected
    transcript.update(b"".join(v.to_bytes(8, "little") for v in expected))
for rounds in range(16):
    for values in cases[:22]:
        expected = permutation(values, rounds)
        for dll in libraries:
            state = (C.c_uint64*20)(*values)
            dll.ZuD1280_plain_Permute_Nrounds(state, rounds)
            assert list(state) == expected
records = []
for outbits in (512, 768, 1024):
    rate = 1280-outbits-64
    lengths = set(range(17))
    for center in (rate, 2*rate, 3*rate):
        lengths.update(center+i for i in (-8, -7, -3, -2, -1, 0, 1, 2, 3, 7, 8))
    lengths.update(rng.randrange(0, 3500) for _ in range(30))
    for bits in sorted(lengths):
        message = bytes(rng.randrange(256) for _ in range(max(1, (bits+7)//8)))
        expected = hash_oracle(message, bits, outbits)
        for dll in libraries:
            source = (C.c_ubyte*len(message)).from_buffer_copy(message)
            output = (C.c_ubyte*(outbits//8))()
            assert dll.CryptHash(outbits, source, bits, output) == 0
            assert bytes(output) == expected, (bits, outbits)
            assert bytes(source) == message
        records.append({"bits": bits, "outbits": outbits, "message_hex": message.hex(), "digest_hex": expected.hex()})
result = {"schema": 1, "status": "PASS", "independent_permutation_cases": len(cases),
    "nrounds_cases": 16*22, "independent_complete_hash_cases": len(records),
    "permutation_transcript_sha256": transcript.hexdigest(), "round_constants": list(RC),
    "scope": "Independent Python 5x4 matrix arithmetic and MSB-first padded bit stream; actual DM full-state feedforward and squeeze.",
    "records": records}
(L / "arithmetic-oracle.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "records"}))
