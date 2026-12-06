"""Parent-only execution: independent integer OCTARX/hash oracle and page gates."""
import argparse
import ctypes as C
import hashlib
import json
import random
import re
from pathlib import Path

MASK = (1 << 64) - 1
U64 = C.c_uint64
PTR = C.c_void_p


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rol(x, n):
    return ((x << n) | (x >> (64 - n))) & MASK


def encrypt(key, counter, state, constants):
    """List-valued recurrence, independent of physical-register renaming."""
    n = len(state)
    m, b, cnt, s = list(key[:16]), list(key[16:]), list(counter), list(state)
    for rc in constants:
        k = [m[0] ^ b[0] ^ cnt[0], m[1] ^ b[1] ^ cnt[1],
             m[8] ^ b[2], m[9] ^ b[3]] + b[4:]
        if n == 4:
            t = s[2] ^ s[3]
            s = s[2:] + [(rol(s[0] ^ k[0] ^ rc, 7) + rol(t ^ k[3], 20)) & MASK,
                         (rol(s[1] ^ k[1], 31) + rol(t ^ k[2], 56)) & MASK]
        else:
            t = s[4] ^ s[5] ^ s[6] ^ s[7]
            left = (18, 33, 47, 60)
            right = (21, 16, 20, 49)
            s = s[4:] + [
                (rol(s[i] ^ k[i] ^ (rc if i == 0 else 0), left[i]) +
                 rol(t ^ k[7-i], right[i])) & MASK for i in range(4)]
        m = [m[6], m[7],
             (rol(m[8], 29) + rol(m[10] ^ m[11], 6)) & MASK,
             (rol(m[9], 63) + rol(m[10] ^ m[11], 12)) & MASK,
             m[10], m[11], m[12], m[13], m[14], m[15],
             (rol(m[0], 14) + rol(m[2] ^ m[3], 19)) & MASK,
             (rol(m[1], 43) + rol(m[2] ^ m[3], 28)) & MASK,
             m[2], m[3], m[4], m[5]]
        b = b[1:] + [rol(b[0], 27 if n == 4 else 47) ^ b[1]]
        cnt = [cnt[1], rol(cnt[0], 2)]
    return s


def array(source, name, count):
    # Only immutable submission literal arrays provide IV/constants.
    match = re.search(r"\b" + name + r"\s*\[\s*(?:\d+|ROUNDS)\s*\]\s*=\s*\{([^}]+)\}", source)
    assert match, name
    values = [int(v, 16) for v in re.findall(r"0x[0-9a-fA-F]+", match[1])]
    assert len(values) == count
    return values


def words(data):
    assert len(data) % 8 == 0
    return [int.from_bytes(data[i:i+8], "big") for i in range(0, len(data), 8)]


def digest(data, bits, t, b, constants, output_bits):
    n = len(t)
    full, rem = divmod(bits, 1024)
    t, b = list(t), list(b)
    tail = bytearray(data[full*128:full*128+(rem+7)//8])
    if rem % 8:
        tail[-1] &= (0xff << (8-rem % 8)) & 0xff
    blocks = [(words(data[i*128:(i+1)*128]), (i+1)*1024) for i in range(full)]
    if rem > (768 if n == 4 else 512):
        blocks.append((words(bytes(tail).ljust(128, b"\0")), bits))
        tail = bytearray()
    for message, count in blocks:
        key = message + b
        low = t[:-1] + [t[-1] ^ 1]
        top = encrypt(key, [0, count], t, constants)
        bottom = encrypt(key, [0, count], low, constants)
        t = [x ^ y for x, y in zip(top, t)]
        b = [x ^ y for x, y in zip(bottom, low)]
    key = t + b + words(bytes(tail).ljust((16-n)*8, b"\0"))
    result = (encrypt(key, [0, bits], [0]*(n-1)+[2], constants) +
              encrypt(key, [0, bits], [0]*(n-1)+[3], constants))
    return b"".join(x.to_bytes(8, "big") for x in result)[:output_bits//8]


def buffer(data, offset=0):
    a = C.create_string_buffer(len(data)+offset+16)
    C.memmove(C.addressof(a)+offset, data, len(data))
    return a, C.addressof(a)+offset


class Page:
    """macOS exact-ending allocation; second page is inaccessible."""
    libc = C.CDLL(None, use_errno=True)
    libc.mmap.argtypes = [PTR, C.c_size_t, C.c_int, C.c_int, C.c_int, C.c_long]
    libc.mmap.restype = PTR
    libc.mprotect.argtypes = [PTR, C.c_size_t, C.c_int]
    libc.munmap.argtypes = [PTR, C.c_size_t]
    libc.getpagesize.restype = C.c_int

    def __init__(self, data):
        self.size = self.libc.getpagesize()
        assert len(data) <= self.size
        self.base = self.libc.mmap(None, 2*self.size, 3, 0x1002, -1, 0)
        assert self.base not in (None, PTR(-1).value), C.get_errno()
        assert self.libc.mprotect(self.base+self.size, self.size, 0) == 0
        self.ptr = self.base+self.size-len(data)
        C.memmove(self.ptr, data, len(data))

    def close(self):
        assert self.libc.munmap(self.base, 2*self.size) == 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--parameter", type=int, choices=(512, 768, 1024), required=True)
    p.add_argument("--module", type=Path, required=True)
    p.add_argument("--module-sha256", required=True)
    p.add_argument("--reference", type=Path, required=True)
    p.add_argument("--reference-sha256", required=True)
    p.add_argument("--witness", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    assert sha(a.module) == a.module_sha256
    assert sha(a.reference) == a.reference_sha256
    assert not a.output.exists()
    n = 4 if a.parameter == 512 else 8
    src = a.reference.read_text()
    iv1, iv2 = array(src, "IV_1", n), array(src, "IV_2", n)
    rc = array(src, "PI" if n == 4 else "E_CONST", 64)
    lib = C.CDLL(str(a.module))
    pair = getattr(lib, f"pqf_octarx_pair{n}")
    pair.argtypes, pair.restype = [PTR]*7, None
    api = lib.CryptHash
    api.argtypes, api.restype = [C.c_int, PTR, U64, PTR], C.c_int
    abi = C.CDLL(str(a.witness)).pqf_hash06_abi_call
    abi.argtypes, abi.restype = [PTR, C.POINTER(PTR)], U64
    rng = random.Random(0x0602+n)
    cases = {"primitive": 0, "api": 0, "abi": 0, "protected_pages": 0}
    transcript = hashlib.sha256()
    for i in range(256):
        special = [0, MASK, 1, 1 << 63, 0xaaaaaaaaaaaaaaaa, 0x5555555555555555]
        def vector(k):
            return [special[i % len(special)] if i < 6 else rng.getrandbits(64)
                    for _ in range(k)]
        key, cnt, x, y, constants = vector(16+n), vector(2), vector(n), vector(n), vector(64)
        expected = [encrypt(key, cnt, x, constants), encrypt(key, cnt, y, constants)]
        raw = [bytes((U64*len(v))(*v)) for v in (key, cnt, x, y, constants)]
        for offset in (0, 1, 7):
            inputs = [buffer(v, offset) for v in raw]
            r, s = buffer(b"\xa5"*(n*8), offset), buffer(b"\xa5"*(n*8), offset)
            args = [v[1] for v in inputs[:4]] + [r[1], s[1], inputs[4][1]]
            assert abi(C.cast(pair, PTR), (PTR*7)(*args)) == 0
            assert C.string_at(r[1], n*8) == bytes((U64*n)(*expected[0]))
            assert C.string_at(s[1], n*8) == bytes((U64*n)(*expected[1]))
            cases["abi"] += 1
            # Output overlap with input/key/counter/constants; all reads precede stores.
            for targets in ((2, 3), (3, 2), (0, 4)):
                inputs = [buffer(v, offset) for v in raw]
                # Counter is too short for a full output and is not used as a target.
                pair(*[v[1] for v in inputs[:4]],
                     inputs[targets[0]][1], inputs[targets[1]][1], inputs[4][1])
                for j in range(2):
                    assert C.string_at(inputs[targets[j]][1], n*8) == bytes((U64*n)(*expected[j]))
                cases["primitive"] += 1
            for delta in (-8, 0, 1, 8):
                inputs = [buffer(v, offset) for v in raw]
                left = 16 + max(0, -delta)
                right = left + delta
                image = bytearray(b"\xa5"*(2*n*8+48))
                arena = C.create_string_buffer(bytes(image), len(image))
                encoded = [bytes((U64*n)(*v)) for v in expected]
                for word in range(n):
                    for j, start in enumerate((left, right)):
                        image[start+word*8:start+(word+1)*8] = encoded[j][word*8:(word+1)*8]
                pair(*[v[1] for v in inputs[:4]],
                     C.addressof(arena)+left, C.addressof(arena)+right, inputs[4][1])
                assert arena.raw == bytes(image), ("output_overlap", i, delta)
                cases["primitive"] += 1
        pages = [Page(v) for v in raw] + [Page(b"\xa5"*(n*8)) for _ in range(2)]
        try:
            pair(*[v.ptr for v in pages[:4]], pages[5].ptr, pages[6].ptr, pages[4].ptr)
            assert C.string_at(pages[5].ptr, n*8) == bytes((U64*n)(*expected[0]))
            assert C.string_at(pages[6].ptr, n*8) == bytes((U64*n)(*expected[1]))
            cases["protected_pages"] += 1
        finally:
            for page in pages:
                page.close()
    lengths = sorted(set(range(66)) | {448, 447, 449} |
                     {k+d for k in range(64, 4097, 64) for d in (-1, 0, 1)})
    for bits in lengths:
        payload = rng.randbytes((bits+7)//8)
        expected = digest(payload, bits, iv1, iv2, rc, a.parameter)
        transcript.update(expected)
        for offset in (0, 1, 7):
            inp = buffer(payload, offset)
            out = C.create_string_buffer(b"\xa5"*(a.parameter//8+32), a.parameter//8+32)
            assert api(a.parameter, inp[1], bits, C.addressof(out)+16) == 0
            assert abi(C.cast(api, PTR), (PTR*7)(
                a.parameter, inp[1], bits, C.addressof(out)+16, 0, 0, 0)) == 0
            cases["abi"] += 1
            assert out.raw == b"\xa5"*16 + expected + b"\xa5"*16
            for delta in (-8, 0, 1, 8):
                size = max(len(payload)+32, a.parameter//8+40)
                buf = C.create_string_buffer(size)
                C.memmove(C.addressof(buf)+16, payload, len(payload))
                assert api(a.parameter, C.addressof(buf)+16, bits, C.addressof(buf)+16+delta) == 0
                assert C.string_at(C.addressof(buf)+16+delta, len(expected)) == expected
            cases["api"] += 5
        page_in, page_out = Page(payload), Page(b"\xa5"*len(expected))
        try:
            assert api(a.parameter, page_in.ptr, bits, page_out.ptr) == 0
            assert C.string_at(page_out.ptr, len(expected)) == expected
            cases["protected_pages"] += 1
        finally:
            page_in.close()
            page_out.close()
    out = C.create_string_buffer(a.parameter//8)
    assert api(a.parameter, None, 0, out) == 0
    assert out.raw == digest(b"", 0, iv1, iv2, rc, a.parameter)
    C.memset(out, 0xa5, C.sizeof(out))
    assert api(a.parameter, None, 1, out) == -1
    assert api(a.parameter-1, None, 0, out) == -1
    assert api(a.parameter, None, 0, None) == -1
    assert out.raw == b"\xa5"*C.sizeof(out)
    a.output.write_text(json.dumps({
        "status": "pass", "parameter": a.parameter, "cases": cases,
        "module_sha256": sha(a.module), "reference_sha256": sha(a.reference),
        "oracle_sha256": sha(__file__), "witness_sha256": sha(a.witness),
        "transcript_sha256": transcript.hexdigest(),
        "coverage": "independent 64-round integers, random constants/counters; base PCS; exact-ending macOS pages"
    }, indent=2)+"\n")


if __name__ == "__main__":
    main()
