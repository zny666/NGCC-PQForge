#!/usr/bin/env python3
"""Deferred independent Neulaser checks. Loads existing libraries; never builds."""
import argparse
import ctypes as C
import hashlib
import json
import mmap
import random
from pathlib import Path

P = (1 << 32) - 5
MASK = (1 << 32) - 1
SBOX = bytes.fromhex(
    "a7129b70b9ea4c734e14013352312b9c"
    "b5f59821f4be0b2abbacec8de1903a38"
    "48d2680fde56e40ee8edcde5f1056186"
    "a913222d029eb27e84dc3c1e69e78eeb"
    "b6d8fbbfa64a1523fda45f71e08b95b8"
    "e6088234926560e98cab10c1c40c374f"
    "46d61b30837be2a5933fddcfcbf7adb3"
    "d0471ac66ab09d7d26648725d59981fa"
    "2f28feee89394df627f2511918d9037f"
    "8ad1c0433dc3ccc50455b13e58bcceaa"
    "07429677d36e8845db1d206f44df66a8"
    "3254a10a7c639497f076726bef3b3580"
    "57741f36f9af6c065324c9f3e3c740fc"
    "5b160dda9ac875f891bd8f59a2ae4ba3"
    "1cffd750792e1785419f2c5cba7aca6d"
    "6711a0c2b729004978625e5ab4d4095d")
OFFSETS = {3: (0, 1, 1, 2, 2, 0, 1, 0),
           4: (0, 1, 2, 0, 1, 3, 3, 2),
           5: (0, 1, 2, 4, 3, 1, 4, 3)}


def rot(x, n):
    n &= 31
    return ((x << n) | (x >> ((32 - n) & 31))) & MASK


def sub(x):
    return sum(SBOX[(x >> n) & 255] << n for n in (0, 8, 16, 24))


def f(a, b, c, d):
    z, t = (a + b) & MASK, c ^ d
    u, v = ((z << 16) | (t >> 16)) & MASK, ((t << 16) | (z >> 16)) & MASK
    left = sub(u ^ rot(u, 2) ^ rot(u, 10) ^ rot(u, 18) ^ rot(u, 24))
    right = sub(v ^ rot(v, 8) ^ rot(v, 14) ^ rot(v, 22) ^ rot(v, 30))
    return ((left ^ rot(b, 8)) + right) & MASK


def linear(row):
    return sum(row[j] * c for j, c in zip(
        (0, 4, 9, 13, 15), (8193, 16777217, 4194304, 9, 524288)))


def update(state, mu, r):
    s = [state[i * 16:(i + 1) * 16] for i in range(mu)]
    phi = [(linear(row) + f(row[15], row[10], row[5], row[0])) % P for row in s]
    gamma = []
    for i in range(mu):
        a = [(i + r % mu + x) % mu for x in OFFSETS[mu]]
        x = s[a[0]][14] ^ rot(s[a[1]][9], 7)
        y = (s[a[2]][9] + s[a[3]][6]) & MASK
        z = s[a[4]][6] ^ rot(s[a[5]][1], 11)
        w = (s[a[6]][1] + s[a[7]][14]) & MASK
        gamma.append(f(x, y, z, w) ^ rot(0x9e3779b9 ^ r ^ i, r + i))
    out = []
    for i, row in enumerate(s):
        t = row[1:] + [(phi[i] ^ gamma[i]) % P]
        for dst, offset, n in ((3, 1, 5), (7, 2, 13), (11, 1 if mu == 3 else 3, 21)):
            t[dst] = (t[dst] ^ rot(gamma[(i + offset) % mu], n)) % P
        out.extend(t)
    return out


def stream(v, key, mu, count):
    material = v + key
    state = [int.from_bytes(material[j:j + 4], "big") for j in range(0, len(material), 4)]
    for r in range(32):
        state = update(state, mu, r)
    out = bytearray()
    r = 32
    while len(out) < count:
        state = update(state, mu, r)
        for i in range(mu):
            a = state[i * 16 + 13] ^ state[((i + 1) % mu) * 16 + 8]
            b = state[((i + 2) % mu) * 16 + 4] ^ state[((i + 3) % mu) * 16 + 2]
            out.extend(((a + b) & MASK).to_bytes(4, "big"))
        r += 1
    return bytes(out[:count])


def hash_model(bits, data, length):
    mu, k, vbits = {512: (3, 960, 576), 768: (4, 1216, 832),
                   1024: (5, 1472, 1088)}[bits]
    # Independent integer-bit padding, including the exact 64-bit length field.
    m = int.from_bytes(data[:(length + 7) // 8], "big")
    if length & 7:
        m >>= 8 - (length & 7)
    zeros = (-length - 65) % k
    padded = (((m << 1) | 1) << (zeros + 64)) | length
    total = length + 65 + zeros
    material = padded.to_bytes(total // 8, "big")
    v = b"".join((rot((0x9e3779b9 * (i + 1)) & MASK, i) ^
                  rot(0x6a09e667 ^ 1024, 7 * i)).to_bytes(4, "big")
                 for i in range(vbits // 32))
    blocks = total // k
    for j in range(blocks):
        vb = vbits // 8
        s = stream(v, material[j * (k // 8):(j + 1) * (k // 8)],
                   mu, vb + (bits // 8 if j == blocks - 1 else 0))
        if j == blocks - 1:
            return s[vb:]
        v = s[:vb - 8] + (int.from_bytes(s[vb - 8:vb], "big") ^ (j + 1)).to_bytes(8, "big")


class Pages:
    """Exact extent at either page edge, with two PROT_NONE neighbors."""
    def __init__(self, size, right):
        self.size = size
        page = mmap.PAGESIZE
        assert 0 <= size <= page
        self.mem = mmap.mmap(-1, page * 3, prot=mmap.PROT_READ | mmap.PROT_WRITE)
        self.anchor = C.c_char.from_buffer(self.mem)
        self.base = C.addressof(self.anchor)
        self.libc = C.CDLL(None, use_errno=True)
        self.libc.mprotect.argtypes = [C.c_void_p, C.c_size_t, C.c_int]
        self.libc.mprotect.restype = C.c_int
        self.protect(self.base, page, 0)
        self.protect(self.base + page * 2, page, 0)
        self.ptr = self.base + page + (page - size if right else 0)

    def protect(self, ptr, size, flags):
        if self.libc.mprotect(ptr, size, flags) != 0:
            raise OSError(C.get_errno(), "mprotect")

    def put(self, data):
        assert len(data) == self.size
        if data:
            C.memmove(self.ptr, data, len(data))

    def read(self):
        return C.string_at(self.ptr, self.size)

    def readonly(self):
        self.protect(self.base + mmap.PAGESIZE, mmap.PAGESIZE, mmap.PROT_READ)

    def close(self):
        del self.anchor
        self.mem.close()


def bind(lib):
    signatures = {
        "CryptHash": ([C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p], C.c_int),
        "pqf_nl_red64": ([C.c_uint64], C.c_uint32),
        "pqf_nl_f": ([C.c_uint32] * 4, C.c_uint32),
        "pqf_nl_sbox_word": ([C.c_uint32], C.c_uint32),
        "pqf_nl_linear": ([C.c_void_p], C.c_uint32),
        "pqf_nl_update_probe": ([C.c_void_p, C.c_uint32], None),
        "pqf_nl_fbatch": ([C.c_void_p, C.c_void_p, C.c_uint32], None),
        "pqf_nl_f4": ([C.c_void_p, C.c_void_p], None)}
    for name, (args, result) in signatures.items():
        fn = getattr(lib, name)
        fn.argtypes, fn.restype = args, result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--released", action="store_true")
    p.add_argument("--modules", type=Path, required=True, help="already-built module root")
    p.add_argument("--reference", type=Path, required=True, help="already-built reference root")
    p.add_argument("--abi-library", type=Path, required=True, help="already-built abi-static.S library")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if not a.released:
        p.error("deferred: parent must release execution")
    if a.output.exists():
        p.error("fresh output file required")
    # Output is deliberately confined to this agent's authorized cache tree.
    home = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-21")
    if not a.output.resolve().is_relative_to(home):
        p.error("output must be under the hash-21 cache tree")
    abi = C.CDLL(str(a.abi_library.resolve()))
    abi.pqf_check_abi.argtypes = [C.c_void_p] + [C.c_uint64] * 4
    abi.pqf_check_abi.restype = C.c_int
    abi.pqf_nl_dirty_count.argtypes = [C.c_void_p, C.c_void_p, C.c_void_p, C.c_uint32]
    abi.pqf_nl_dirty_count.restype = None
    rng = random.Random(0x4e45554c41534552)
    records, pins = [], {}
    for bits, mu, k in ((512, 3, 960), (768, 4, 1216), (1024, 5, 1472)):
        relative = Path("hash-21/lib") / f"libNeulaser-{bits}.so"
        paths = [a.modules / relative, a.reference / relative]
        for path in paths:
            pins[str(path.resolve())] = hashlib.sha256(path.read_bytes()).hexdigest()
        lib, ref = [C.CDLL(str(path.resolve())) for path in paths]
        bind(lib)
        ref.CryptHash.argtypes = lib.CryptHash.argtypes
        ref.CryptHash.restype = C.c_int
        checks = 0
        for x in [0, 1, P - 1, P, P + 1, MASK, 1 << 32, (1 << 64) - 1] + [
                rng.getrandbits(64) for _ in range(1024)]:
            assert lib.pqf_nl_red64(x) == x % P
            checks += 1
        for x in range(256):
            assert lib.pqf_nl_sbox_word(x * 0x01010101) == SBOX[x] * 0x01010101
        checks += 256
        for _ in range(256):
            args = [rng.getrandbits(32) for _ in range(4)]
            assert lib.pqf_nl_f(*args) == f(*args)
            words = [rng.getrandbits(32) for _ in range(16)]
            row = (C.c_uint32 * 16)(*words)
            assert lib.pqf_nl_linear(row) == linear(words) % P
            checks += 2
        for right in (False, True):
            page = Pages(64, right)
            words = [MASK] * 16
            try:
                page.put(b"".join(x.to_bytes(4, "little") for x in words))
                page.readonly()
                assert lib.pqf_nl_linear(page.ptr) == linear(words) % P
            finally:
                page.close()
            checks += 1
        # Full uint32 round domain, wrap, module-routing and rotation boundaries.
        rounds = sorted(set(range(65)) | {255, 256, 65535, 0x7fffffff, MASK - 1, MASK})
        for r in rounds:
            for value in (0, MASK, None):
                words = [rng.getrandbits(32) if value is None else value for _ in range(mu * 16)]
                for right in (False, True):
                    page = Pages(mu * 64, right)
                    try:
                        page.put(b"".join(x.to_bytes(4, "little") for x in words))
                        lib.pqf_nl_update_probe(page.ptr, r)
                        expected = b"".join(x.to_bytes(4, "little") for x in update(words, mu, r))
                        assert page.read() == expected, (bits, "update", r)
                    finally:
                        page.close()
                    checks += 1
        chain = [rng.getrandbits(32) for _ in range(mu * 16)]
        state = (C.c_uint32 * (mu * 16))(*chain)
        for r in range(192):
            lib.pqf_nl_update_probe(state, r)
            chain = update(chain, mu, r)
            assert list(state) == chain
            checks += 1
        for count in (0, 1, 2, 3, 5, 17):
            words = [rng.getrandbits(32) for _ in range(count * 16)]
            expected = b"".join(f(*words[j * 16 + lane:j * 16 + 16:4]).to_bytes(4, "little")
                                for j in range(count) for lane in range(4))
            for right in (False, True):
                src, dst = Pages(count * 64, right), Pages(count * 16, right)
                try:
                    src.put(b"".join(x.to_bytes(4, "little") for x in words))
                    src.readonly()
                    lib.pqf_nl_fbatch(dst.ptr, src.ptr, count)
                    assert dst.read() == expected
                    abi.pqf_nl_dirty_count(C.cast(lib.pqf_nl_fbatch, C.c_void_p),
                                           dst.ptr, src.ptr, count)
                    assert dst.read() == expected
                    if count == 1:
                        lib.pqf_nl_f4(dst.ptr, src.ptr)
                        assert dst.read() == expected
                finally:
                    src.close()
                    dst.close()
                checks += 1
            # Exact input/output alias is safe: each whole group loads before store.
            buf = (C.c_uint32 * max(1, count * 16))(*words)
            lib.pqf_nl_fbatch(buf, buf, count)
            assert C.string_at(buf, count * 16) == expected
            checks += 1
        lib.pqf_nl_fbatch(None, None, 0)
        abi.pqf_nl_dirty_count(C.cast(lib.pqf_nl_fbatch, C.c_void_p), None, None, 0)
        lengths = set(range(17)) | {447, 448, 449, 4096 * 8}
        lengths |= {blocks * k + d for blocks in (1, 2, 3)
                    for d in (-65, -64, -63, -9, -8, -1, 0, 1, 7, 8, 9)}
        for length in sorted(lengths):
            data = rng.randbytes((length + 7) // 8)
            expected = hash_model(bits, data, length)
            for right in (False, True):
                src, dst = Pages(len(data), right), Pages(bits // 8, right)
                try:
                    src.put(data)
                    src.readonly()
                    assert lib.CryptHash(bits, src.ptr, length, dst.ptr) == 0
                    assert dst.read() == expected, (bits, "hash", length)
                    assert src.read() == data
                    assert ref.CryptHash(bits, src.ptr, length, dst.ptr) == 0
                    assert dst.read() == expected, (bits, "reference", length)
                    assert lib.CryptHash(bits, src.ptr, length, None) == -1
                    assert lib.CryptHash(bits, None, 1, dst.ptr) == -1
                    for wrong in (0, 256, 512, 768, 1024, 2048):
                        if wrong != bits:
                            dst.put(b"\xa5" * (bits // 8))
                            assert lib.CryptHash(wrong, src.ptr, length, dst.ptr) == -2
                            assert dst.read() == b"\xa5" * (bits // 8)
                    if not length:
                        assert lib.CryptHash(bits, None, 0, dst.ptr) == 0
                        assert dst.read() == expected
                finally:
                    src.close()
                    dst.close()
                checks += 1
            if length & 7:
                other = data[:-1] + bytes([data[-1] ^ ((1 << (8 - (length & 7))) - 1)])
                src = C.create_string_buffer(other)
                dst = C.create_string_buffer(bits // 8)
                assert lib.CryptHash(bits, src, length, dst) == 0
                assert dst.raw == expected, (bits, "ignored partial bits", length)
            # Public API allows overlap: digest is written only after message consumption.
            for msg_off, out_off in ((16, 16), (16, 17), (17, 16)):
                size = max(msg_off + len(data), out_off + bits // 8) + 16
                buf = C.create_string_buffer(b"\xa5" * size, size)
                C.memmove(C.byref(buf, msg_off), data, len(data))
                before = buf.raw
                assert lib.CryptHash(bits, C.byref(buf, msg_off), length,
                                     C.byref(buf, out_off)) == 0
                assert buf.raw[out_off:out_off + bits // 8] == expected
                assert buf.raw[:out_off] == before[:out_off]
                assert buf.raw[out_off + bits // 8:] == before[out_off + bits // 8:]
                checks += 1
        row = (C.c_uint32 * 16)()
        batch_in, batch_out = (C.c_uint32 * 32)(), (C.c_uint32 * 8)()
        msg, dst = C.create_string_buffer(b"\x37" * 56), C.create_string_buffer(bits // 8)
        calls = [(lib.pqf_nl_red64, ((1 << 64) - 1, 0, 0, 0)),
                 (lib.pqf_nl_f, (MASK, P, 1, 2)),
                 (lib.pqf_nl_sbox_word, (MASK, 0, 0, 0)),
                 (lib.pqf_nl_linear, (C.addressof(row), 0, 0, 0)),
                 (lib.pqf_nl_update_probe, (C.addressof(state), MASK, 0, 0)),
                 (lib.pqf_nl_f4, (C.addressof(batch_out), C.addressof(batch_in), 0, 0)),
                 (lib.pqf_nl_fbatch, (C.addressof(batch_out), C.addressof(batch_in), 2, 0)),
                 (lib.CryptHash, (bits, C.addressof(msg), 448, C.addressof(dst)))]
        for fn, args in calls:
            assert abi.pqf_check_abi(C.cast(fn, C.c_void_p), *args) == 0, (bits, "ABI", fn)
            checks += 1
        records.append({"bits": bits, "status": "pass", "checks": checks})
        print(f"Neulaser-{bits}: independent math/API/ABI/pages PASS", flush=True)
    assert all(hashlib.sha256(Path(path).read_bytes()).hexdigest() == pin
               for path, pin in pins.items()), "module changed during checks"
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({
        "status": "pass", "records": records, "module_sha256": pins,
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "abi_library_sha256": hashlib.sha256(a.abi_library.read_bytes()).hexdigest(),
        "full_frozen_kat": "separate mandatory parent gate",
        "xof": "not exposed by Neulaser public API"}, indent=2) + "\n")


if __name__ == "__main__":
    main()
