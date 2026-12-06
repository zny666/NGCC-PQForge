"""Independent 3x8 integer permutation and MSB bitstream sponge oracle."""
import ctypes as CT
import hashlib
import json
from pathlib import Path
import random
import sys

MASK = (1 << 64) - 1
RC = (0x58, 0x38, 0x3C0, 0xD0, 0x120, 0x14,
      0x60, 0x2C, 0x380, 0xF0, 0x1A0, 0x12)


def rot(x, n):
    return ((x << n) | (x >> (64-n))) & MASK


def rho(a):
    return [a[0][:], [rot(a[1][(x+5) % 8], 3) for x in range(8)],
            [a[2][(x+3) % 8] for x in range(8)]]


def permutation(state, rounds=12):
    rounds = min(rounds, 12)
    a = [[int.from_bytes(state[(y*8+x)*8:(y*8+x+1)*8], "little")
          for x in range(8)] for y in range(3)]
    for rc in RC[12-rounds:]:
        a[0][0] ^= rc
        for x in range(8):
            a[0][x] ^= (MASK ^ a[1][x]) & a[2][x]
            a[1][x] ^= (MASK ^ a[2][x]) & a[0][x]
            a[2][x] ^= (MASK ^ a[0][x]) & a[1][x]
        a = rho(a)
        p = [a[0][x] ^ a[1][x] ^ a[2][x] for x in range(8)]
        e = [rot(p[(x-1) % 8], 20) ^ rot(p[(x-1) % 8], 56) for x in range(8)]
        a = rho([[a[y][x] ^ e[x] for x in range(8)] for y in range(3)])
    return b"".join(v.to_bytes(8, "little") for row in a for v in row)


def digest(identity, message, bits, output_bits):
    assert identity in ("hash-30", "hash-31", "hash-32")
    assert output_bits in (512, 768, 1024)
    rate = 1536-output_bits-64
    rb = rate//8
    state = bytes(191)+bytes([{512: 1, 768: 2, 1024: 4}[output_bits]]) \
        if identity == "hash-31" else bytes(192)
    stream = [(message[i//8] >> (7-i % 8)) & 1 for i in range(bits)]
    stream.extend((0, 1, 1))
    stream.extend([0]*((rate-1-len(stream) % rate) % rate))
    stream.append(1)
    for start in range(0, len(stream), rate):
        block = bytes(sum(stream[start+j*8+k] << (7-k) for k in range(8)) for j in range(rb))
        old = bytes(a ^ b for a, b in zip(state, block+bytes(192-rb)))
        transformed = permutation(old, 6 if identity == "hash-32" else 12)
        begin = 0 if identity == "hash-30" else rb
        state = transformed[:begin]+bytes(a ^ b for a, b in zip(transformed[begin:], old[begin:]))
        if identity == "hash-32":
            state = permutation(state, 6)
    out = bytearray()
    take = 8 if identity == "hash-31" else rb
    while len(out) < output_bits//8:
        out.extend(state[:min(take, output_bits//8-len(out))])
        if len(out) < output_bits//8:
            state = permutation(state)
    return bytes(out)


def main():
    identity, library, destination = sys.argv[1:]
    library = Path(library).resolve(strict=True)
    api = CT.CDLL(str(library), mode=CT.RTLD_LOCAL)
    u8 = CT.c_ubyte
    api.CryptHash.argtypes = [CT.c_int, CT.POINTER(u8), CT.c_ulonglong, CT.POINTER(u8)]
    api.CryptHash.restype = CT.c_int
    rng = random.Random(0x1536)
    vectors = [bytes(192), bytes([255])*192]
    for bit in range(1536):
        b = bytearray(192)
        b[bit//8] = 1 << (bit % 8)
        vectors.append(bytes(b))
    vectors += [rng.randbytes(192) for _ in range(32)]
    permutations = []
    fn = api.ZuD1536_plain_Permute_Nrounds
    fn.argtypes, fn.restype = [CT.c_void_p, CT.c_uint], None
    for rounds in (0, 1, 2, 6, 11, 12, 13, 0xffffffff):
        for index, state in enumerate(vectors):
            guarded = (u8*224)(*([0xa5]*224))
            CT.memmove(CT.addressof(guarded)+16, state, 192)
            fn(CT.addressof(guarded)+16, rounds)
            expected = permutation(state, rounds)
            assert bytes(guarded) == bytes([0xa5])*16+expected+bytes([0xa5])*16, (rounds, index)
        permutations.append({"rounds": rounds, "vectors": len(vectors)})
    for rounds in (6, 12):
        fixed = getattr(api, f"ZuD1536_plain_Permute_{rounds}rounds")
        fixed.argtypes, fixed.restype = [CT.c_void_p], None
        for state in vectors[-32:]:
            buffer = (u8*192).from_buffer_copy(state)
            fixed(buffer)
            assert bytes(buffer) == permutation(state, rounds)
    records = []
    for output_bits in (512, 768, 1024):
        rate = 1536-output_bits-64
        lengths = set(range(17)) | {448, 8191, 8192}
        for center in (rate, 2*rate, 3*rate):
            lengths.update(center+d for d in (-8, -7, -3, -2, -1, 0, 1, 2, 3, 7, 8))
        for bits in sorted(lengths):
            for pattern in range(2):
                message = bytes((i*37+bits+pattern*113) % 256
                                for i in range(max(1, (bits+7)//8)))
                source = (u8*len(message)).from_buffer_copy(message)
                target = (u8*256)(*([0xa5]*256))
                expected = digest(identity, message, bits, output_bits)
                assert api.CryptHash(output_bits, source, bits, target) == 0
                assert bytes(target) == expected+bytes([0xa5])*(256-len(expected)), (identity, output_bits, bits)
                assert bytes(source) == message
                records.append(dict(message_bits=bits, output_bits=output_bits, pattern=pattern,
                                    expected_digest_hex=expected.hex(), exact_equal=True))
    result = dict(status="PASS", id=identity, checks=len(records), permutation_records=permutations,
                  permutation_basis_bits=1536, fixed_round_checks=64, records=records,
                  library=str(library), library_sha256=hashlib.sha256(library.read_bytes()).hexdigest(),
                  oracle_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  official_vectors=False, scope="Independent integer 3x8 sequential chi, rho, theta20/56; full MSB sponge digest.")
    Path(destination).write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: result[k] for k in ("status", "id", "checks")}), flush=True)


if __name__ == "__main__":
    main()
