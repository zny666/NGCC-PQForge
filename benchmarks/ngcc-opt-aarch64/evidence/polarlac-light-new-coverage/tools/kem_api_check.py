"""Actual vendor KEM API parity, guards, failure contracts and DRNG bytes."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys
L = Path(sys.argv[3])
def lib(side):
    return Path(sys.argv[1 if side == "installed" else 2])
def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")


U = C.c_ulonglong
B = C.c_ubyte
P = C.POINTER(B)
MASK = (1 << 64) - 1


class Guard:
    def __init__(self, size, offset=0, content=None):
        self.size, self.offset = size, 32 + offset
        self.raw = (B * (size + 80))(*([0xA5] * (size + 80)))
        self.ptr = C.cast(C.byref(self.raw, self.offset), P)
        if content is not None:
            C.memmove(self.ptr, content, size)

    def data(self):
        return C.string_at(self.ptr, self.size)

    def check(self):
        data = bytes(self.raw)
        assert data[:self.offset] == bytes([0xA5]) * self.offset
        assert data[self.offset + self.size:] == bytes([0xA5]) * (80 - self.offset)


class API:
    def __init__(self, side):
        self.d = C.CDLL(str(lib(side)), mode=C.RTLD_LOCAL)
        self.ctx = (B * 165).in_dll(self.d, "drng_algorithm")
        self.d.init_random_number.argtypes = [C.c_void_p, P, U]
        self.d.get_random_number.argtypes = [C.c_void_p, P, U]
        self.d.kem_keygen.argtypes = [P, C.POINTER(U), P, C.POINTER(U)]
        self.d.kem_enc.argtypes = [P, U, P, C.POINTER(U), P, C.POINTER(U)]
        self.d.kem_dec.argtypes = [P, U, P, U, P, C.POINTER(U)]
        for name in ("kem_get_pk_len_bytes", "kem_get_sk_len_bytes", "kem_get_ct_len_bytes", "kem_get_ss_len_bytes"):
            getattr(self.d, name).restype = U
        assert [getattr(self.d, name)() for name in
                ("kem_get_pk_len_bytes", "kem_get_sk_len_bytes", "kem_get_ct_len_bytes", "kem_get_ss_len_bytes")] == [530, 1570, 608, 16]

    def seed(self, seed):
        value = (B * len(seed)).from_buffer_copy(seed)
        assert self.d.init_random_number(self.ctx, value, len(seed)) == 0

    def state(self):
        return bytes(self.ctx)

    def draw(self):
        out = (B * 64)()
        assert self.d.get_random_number(self.ctx, out, 512) == 0
        return bytes(out), self.state()


apis = [API(s) for s in ("installed", "candidate")]
records, failures, crosses, rejection = [], 0, 0, 0
for case in range(30):
    seed = bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
    sides = []
    for api in apis:
        api.seed(seed)
        pk, sk, ct, ss = [Guard(n, case % 16) for n in (530, 1570, 608, 16)]
        pkl, skl, ctl, ssl = [U(0x123456) for _ in range(4)]
        assert api.d.kem_keygen(pk.ptr, C.byref(pkl), sk.ptr, C.byref(skl)) == 0
        assert (pkl.value, skl.value) == (530, 1570)
        kgstate = api.state()
        pk_before, sk_before = pk.data(), sk.data()
        assert api.d.kem_enc(pk.ptr, 530, ss.ptr, C.byref(ssl), ct.ptr, C.byref(ctl)) == 0
        assert (ssl.value, ctl.value) == (16, 608) and pk.data() == pk_before
        encstate = api.state()
        received, rl = Guard(16, (case + 3) % 16), U(0)
        assert api.d.kem_dec(sk.ptr, 1570, ct.ptr, 608, received.ptr, C.byref(rl)) == 0
        assert rl.value == 16 and received.data() == ss.data() and sk.data() == sk_before
        assert api.state() == encstate
        for g in (pk, sk, ct, ss, received): g.check()
        sides.append({"pk": pk.data().hex(), "sk": sk.data().hex(), "ct": ct.data().hex(),
                      "ss": ss.data().hex(), "keygen_drng": kgstate.hex(),
                      "encaps_drng": encstate.hex(), "decaps_drng": api.state().hex()})
    assert sides[0] == sides[1]
    records.append(sides[0])
    item = sides[0]
    for api in apis:
        sk = Guard(1570, case % 16, bytes.fromhex(item["sk"]))
        ct = Guard(608, case % 16, bytes.fromhex(item["ct"]))
        out, ol = Guard(16), U(333)
        before = api.state()
        assert api.d.kem_dec(sk.ptr, 1570, ct.ptr, 608, out.ptr, C.byref(ol)) == 0
        assert out.data().hex() == item["ss"] and api.state() == before
        sk.check(); ct.check(); out.check()
        crosses += 1
    # Mutate every ciphertext byte across the first record, plus representative
    # arbitrary serialized secret-key words and stored public/reject-key regions.
    mutations = [(i, "ct") for i in range(608)] if case == 0 else [(case * 19 % 608, "ct")]
    if case == 0: mutations += [(i, "sk") for i in (0, 1, 2, 511, 1023, 1024, 1553, 1554, 1569)]
    for offset, kind in mutations:
        results = []
        for api in apis:
            skb, ctb = bytearray.fromhex(item["sk"]), bytearray.fromhex(item["ct"])
            (skb if kind == "sk" else ctb)[offset] ^= 128
            sk, ct, out = Guard(1570, 1, bytes(skb)), Guard(608, 7, bytes(ctb)), Guard(16, 15)
            ol, before = U(777), api.state()
            rc = api.d.kem_dec(sk.ptr, 1570, ct.ptr, 608, out.ptr, C.byref(ol))
            assert rc == 0 and ol.value == 16 and api.state() == before
            assert sk.data() == bytes(skb) and ct.data() == bytes(ctb)
            for g in (sk, ct, out): g.check()
            results.append((rc, ol.value, out.data(), api.state(), api.draw()))
        assert results[0] == results[1]
        if kind == "ct": assert results[0][2].hex() != item["ss"]
        rejection += 1

# Every NULL argument and all invalid-length branches. No buffer/length/state write.
for kind in ("keygen", "enc", "dec"):
    arity = {"keygen": 4, "enc": 6, "dec": 6}[kind]
    pointers = {"keygen": range(4), "enc": (0, 2, 3, 4, 5), "dec": (0, 2, 4, 5)}[kind]
    tests = [("null", i, 0) for i in pointers]
    if kind == "enc": tests += [("length", 1, n) for n in (0, 529, 531, MASK)]
    if kind == "dec": tests += [("length", i, n) for i, expected in ((1, 1570), (3, 608))
                               for n in (0, expected - 1, expected + 1, MASK)]
    for test, i, n in tests:
        results = []
        for api in apis:
            api.seed(bytes(range(48)))
            guards = [Guard(n) for n in (530, 1570, 608, 16)]
            pk, sk, ct, ss = [g.ptr for g in guards]
            lengths = [U(999) for _ in range(4)]
            pl, sl, cl, ssl = [C.byref(x) for x in lengths]
            args = {"keygen": [pk, pl, sk, sl], "enc": [pk, 530, ss, ssl, ct, cl],
                    "dec": [sk, 1570, ct, 608, ss, ssl]}[kind]
            args[i] = None if test == "null" else n
            before = api.state()
            raw = [bytes(g.raw) for g in guards]
            rc = getattr(api.d, "kem_" + kind)(*args)
            expected_rc = (-1 if kind in ("keygen", "enc") else -2) if test == "null" else (-2 if kind == "enc" else -3)
            assert rc == expected_rc and api.state() == before
            assert [bytes(g.raw) for g in guards] == raw and [x.value for x in lengths] == [999] * 4
            results.append((rc, api.state(), api.draw()))
        assert results[0] == results[1]
        failures += 1
save(L / "api-full-records.json", records)
save(L / "api-parity.json", {"status": "PASS", "full_records": len(records),
    "cross_decapsulations": crosses, "implicit_rejection_and_mutated_sk_cases": rejection,
    "null_or_length_failures": failures, "exact_drng_state_bytes": 165,
    "post_failure_draw_bytes": 64, "byte_offsets": list(range(16)),
    "limitations": ["No induced bit_xof/allocation/DRNG internal failures; no unsupported overlapping KEM buffers.",
                    "ctypes harness and loaded ordinary modules are not sanitizer-instrumented."]})
print(json.dumps(json.loads((L / "api-parity.json").read_text()), indent=2))
