"""Independent direct KEM parity; invoke through run_four_native.py."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys

U8 = C.c_ubyte
U64 = C.c_ulonglong
PTR = C.POINTER(U8)
LP = C.POINTER(U64)


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Guard:
    def __init__(self, size, content=None):
        self.size = size
        self.storage = (U8 * (size + 64))(*([0xA5] * (size + 64)))
        self.pointer = C.cast(C.byref(self.storage, 32), PTR)
        if content is not None:
            assert len(content) == size
            C.memmove(self.pointer, content, size)

    def bytes(self):
        self.check()
        return bytes(self.storage)[32:32 + self.size]

    def check(self):
        data = bytes(self.storage)
        assert data[:32] == data[-32:] == bytes([0xA5]) * 32


class API:
    def __init__(self, path):
        self.path = Path(path).resolve(strict=True)
        self.lib = C.CDLL(str(self.path), mode=C.RTLD_LOCAL)
        signatures = {
            "ngcc_seed": [PTR, U64], "ngcc_random": [PTR, U64],
            "kem_keygen": [PTR, LP, PTR, LP],
            "kem_enc": [PTR, U64, PTR, LP, PTR, LP],
            "kem_dec": [PTR, U64, PTR, U64, PTR, LP]}
        for name, args in signatures.items():
            fn = getattr(self.lib, name)
            fn.argtypes, fn.restype = args, C.c_int
        self.sizes = {}
        for key in ("pk", "sk", "ct", "ss"):
            fn = getattr(self.lib, f"kem_get_{key}_len_bytes")
            fn.argtypes, fn.restype = [], U64
            value = fn()
            assert 0 < value <= 64 * 1024 * 1024
            self.sizes[key] = value

    def seed(self, seed):
        value = Guard(len(seed), seed)
        assert self.lib.ngcc_seed(value.pointer, len(seed)) == 0
        assert value.bytes() == seed

    def random(self):
        out = Guard(37)
        assert self.lib.ngcc_random(out.pointer, 37 * 8) == 0
        return out.bytes()

    def keygen(self, seed):
        self.seed(seed)
        pk, sk = (Guard(self.sizes[k]) for k in ("pk", "sk"))
        pl, sl = U64(0x12345678), U64(0x12345678)
        status = self.lib.kem_keygen(pk.pointer, C.byref(pl), sk.pointer, C.byref(sl))
        assert status == 0 and (pl.value, sl.value) == (pk.size, sk.size)
        return status, pl.value, sl.value, pk.bytes(), sk.bytes(), self.random()

    def enc(self, seed, pk_bytes, claimed=None):
        self.seed(seed)
        pk = Guard(len(pk_bytes), pk_bytes)
        ss, ct = (Guard(self.sizes[k]) for k in ("ss", "ct"))
        sl, cl = U64(0x12345678), U64(0x12345678)
        status = self.lib.kem_enc(pk.pointer, pk.size if claimed is None else claimed,
                                  ss.pointer, C.byref(sl), ct.pointer, C.byref(cl))
        assert pk.bytes() == pk_bytes
        return status, sl.value, cl.value, ss.bytes(), ct.bytes(), self.random()

    def dec(self, seed, sk_bytes, ct_bytes, sk_claimed=None, ct_claimed=None):
        self.seed(seed)
        sk, ct = Guard(len(sk_bytes), sk_bytes), Guard(len(ct_bytes), ct_bytes)
        ss, sl = Guard(self.sizes["ss"]), U64(0x12345678)
        status = self.lib.kem_dec(
            sk.pointer, sk.size if sk_claimed is None else sk_claimed,
            ct.pointer, ct.size if ct_claimed is None else ct_claimed,
            ss.pointer, C.byref(sl))
        assert sk.bytes() == sk_bytes and ct.bytes() == ct_bytes
        return status, sl.value, ss.bytes(), self.random()


def record(values):
    return [{"bytes": len(v), "sha256": sha(v)} if isinstance(v, bytes) else v
            for v in values]


def main():
    installed, candidate, output = sys.argv[1:]
    apis = [API(installed), API(candidate)]
    assert apis[0].sizes == apis[1].sizes
    records, count = [], 0

    def equal(label, results):
        nonlocal count
        assert results[0] == results[1], label
        count += 1
        records.append({"case": label, "exact_equal": True, "observed": record(results[0])})
        return results[0]

    for case in range(6):
        seed = bytes((17 * case + i) % 256 for i in range(48))
        enc_seed = bytes((29 * case + 3 * i + 1) % 256 for i in range(48))
        dec_seed = bytes((31 * case + 7 * i + 2) % 256 for i in range(48))
        kg = [api.keygen(seed) for api in apis]
        _, _, _, pk, sk, _ = equal(f"{case}/keygen", kg)
        encaps = [api.enc(enc_seed, pk) for api in apis]
        status, sl, cl, secret, ciphertext, _ = equal(f"{case}/encaps", encaps)
        assert status == 0 and sl == apis[0].sizes["ss"] and cl == apis[0].sizes["ct"]
        dec = equal(f"{case}/decaps", [api.dec(dec_seed, sk, ciphertext) for api in apis])
        assert dec[0] == 0 and dec[1] == len(secret) and dec[2] == secret
        for producer in range(2):
            # Each side consumes the other library's actual private key and ciphertext.
            other = 1 - producer
            cross = apis[producer].dec(dec_seed, kg[other][4], encaps[other][4])
            assert cross == dec
            records.append({"case": f"{case}/cross-{producer}", "exact_equal": True,
                            "observed": record(cross)})
        for position in sorted({0, len(ciphertext) // 2, len(ciphertext) - 1}):
            corrupt = bytearray(ciphertext)
            corrupt[position] ^= 0x80
            equal(f"{case}/corrupt-{position}",
                  [api.dec(dec_seed, sk, bytes(corrupt)) for api in apis])
        # Claim lengths differ, but all physical input/output buffers remain full-sized.
        # Some installed APIs ignore these claims; their actual behavior is preserved.
        for claim in (0, len(pk) - 1, len(pk) + 1):
            equal(f"{case}/pk-claim-{claim}", [api.enc(enc_seed, pk, claim) for api in apis])
        for claim in (0, len(sk) - 1, len(sk) + 1):
            equal(f"{case}/sk-claim-{claim}",
                  [api.dec(dec_seed, sk, ciphertext, sk_claimed=claim) for api in apis])
        for claim in (0, len(ciphertext) - 1, len(ciphertext) + 1):
            equal(f"{case}/ct-claim-{claim}",
                  [api.dec(dec_seed, sk, ciphertext, ct_claimed=claim) for api in apis])
    result = {
        "status": "PASS", "cases": 6, "paired_exact_checks": count, "cross_decapsulations": 12,
        "guard_bytes_per_boundary": 32, "libraries": [
            {"path": str(api.path), "sha256": sha(api.path.read_bytes())} for api in apis],
        "sizes": apis[0].sizes, "records": records,
        "scope": "Full exact pk/sk/ct/ss and actual lengths/return codes; input bytes unchanged; post-operation DRNG equality.",
        "limitations": "No NULL pointers or physically short input allocation; no new rejection convention; ordinary native libraries, no sanitizer claim."}
    Path(output).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "status", "cases", "paired_exact_checks", "cross_decapsulations", "sizes")}))


if __name__ == "__main__":
    main()
