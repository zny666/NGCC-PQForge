"""Independent integer/bitstream oracle for the three actual ZC-1280 APIs."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys

MASK = (1 << 64) - 1
RC = (0x58, 0x38, 0x3C0, 0xD0, 0x120, 0x14,
      0x60, 0x2C, 0x380, 0xF0, 0x1A0, 0x12)


def rot(value, count):
    return ((value << count) | (value >> (64 - count))) & MASK


def rho(rows):
    shifts = (0, -1, 1, 0, 2)
    rotations = (0, 5, 24, 1, 3)
    return [[rot(rows[y][(x + shifts[y]) % 4], rotations[y])
             if rotations[y] else rows[y][x] for x in range(4)] for y in range(5)]


def permutation(state, rounds=12):
    rows = [[int.from_bytes(state[(y * 4 + x) * 8:(y * 4 + x + 1) * 8], "little")
             for x in range(4)] for y in range(5)]
    for rc in RC[12 - rounds:]:
        rows[0][0] ^= rc
        rows = [[rows[y][x] ^ ((MASK ^ rows[(y + 1) % 5][x]) &
                               rows[(y + 2) % 5][x]) for x in range(4)] for y in range(5)]
        rows = rho(rows)
        parity = [rows[0][x] ^ rows[1][x] ^ rows[2][x] ^
                  rows[3][x] ^ rows[4][x] for x in range(4)]
        effects = [rot(parity[(x - 1) % 4], 5) ^
                   rot(parity[(x - 1) % 4], 14) for x in range(4)]
        rows = rho([[rows[y][x] ^ effects[x] for x in range(4)] for y in range(5)])
    return b"".join(value.to_bytes(8, "little") for row in rows for value in row)


def digest(identity, message, bits, output_bits):
    assert identity in ("hash-30", "hash-31", "hash-32")
    assert output_bits in (512, 768, 1024)
    rate = 1280 - output_bits - 64
    rb = rate // 8
    state = bytes(159) + bytes([{512: 1, 768: 2, 1024: 4}[output_bits]]) \
        if identity == "hash-31" else bytes(160)
    stream = [(message[i // 8] >> (7 - i % 8)) & 1 for i in range(bits)]
    stream.extend((0, 1, 1))
    stream.extend([0] * ((rate - 1 - len(stream) % rate) % rate))
    stream.append(1)
    assert len(stream) % rate == 0
    for start in range(0, len(stream), rate):
        block = bytes(sum(stream[start + j * 8 + k] << (7 - k) for k in range(8))
                      for j in range(rb))
        old = bytes(a ^ b for a, b in zip(state, block + bytes(160 - rb)))
        transformed = permutation(old, 6 if identity == "hash-32" else 12)
        begin = 0 if identity == "hash-30" else rb
        state = transformed[:begin] + bytes(a ^ b for a, b in
                                            zip(transformed[begin:], old[begin:]))
        if identity == "hash-32":
            state = permutation(state, 6)
    out = bytearray()
    take = 8 if identity == "hash-31" else rb
    while len(out) < output_bits // 8:
        out.extend(state[:min(take, output_bits // 8 - len(out))])
        if len(out) < output_bits // 8:
            state = permutation(state)
    return bytes(out)


def main():
    identity, library, destination = sys.argv[1:]
    library = Path(library).resolve(strict=True)
    api = C.CDLL(str(library), mode=C.RTLD_LOCAL)
    u8 = C.c_ubyte
    api.CryptHash.argtypes = [C.c_int, C.POINTER(u8), C.c_ulonglong, C.POINTER(u8)]
    api.CryptHash.restype = C.c_int
    records = []
    for output_bits in (512, 768, 1024):
        rate = 1280 - output_bits - 64
        lengths = set(range(17))
        for center in (rate, 2 * rate, 3 * rate):
            lengths.update(center + d for d in (-8, -7, -3, -2, -1, 0, 1, 2, 3, 7, 8))
        for bits in sorted(lengths):
            for pattern in range(2):
                message = bytes((i * 37 + bits + pattern * 113) % 256
                                for i in range(max(1, (bits + 7) // 8)))
                source = (u8 * len(message)).from_buffer_copy(message)
                target = (u8 * 160)(*([0xA5] * 160))
                expected = digest(identity, message, bits, output_bits)
                assert api.CryptHash(output_bits, source, bits, target) == 0
                assert bytes(target) == expected + bytes([0xA5]) * (160 - len(expected)), (
                    identity, output_bits, bits, pattern)
                assert bytes(source) == message
                records.append(dict(message_bits=bits, output_bits=output_bits,
                                    pattern=pattern, expected_digest_hex=expected.hex(),
                                    exact_equal=True))
    result = dict(status="PASS", id=identity, checks=len(records),
                  library=str(library), library_sha256=hashlib.sha256(library.read_bytes()).hexdigest(),
                  oracle_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope="Independent integer permutation and MSB bitstream padding; generated full digest records.",
                  official_vectors=False, records=records)
    Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "id", "checks")}))


if __name__ == "__main__":
    main()
