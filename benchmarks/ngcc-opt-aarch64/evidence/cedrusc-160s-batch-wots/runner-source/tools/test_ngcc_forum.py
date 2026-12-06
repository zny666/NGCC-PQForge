#!/usr/bin/env python3
"""Targeted forum regressions against actual reference shared libraries."""
import argparse
import ctypes as C
import hashlib
import importlib.util
import json
from pathlib import Path
import re

U8, ULL = C.c_ubyte, C.c_ulonglong
PTR = C.POINTER(U8)


def array(data):
    return (U8 * len(data)).from_buffer_copy(data)


def kem(path):
    lib = C.CDLL(str(path))
    lib.ngcc_seed.argtypes = [PTR, ULL]
    lib.ngcc_seed.restype = C.c_int
    for name in ("pk", "sk", "ct", "ss"):
        getattr(lib, f"kem_get_{name}_len_bytes").restype = ULL
    lib.kem_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
    lib.kem_enc.argtypes = [PTR, ULL, PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
    lib.kem_dec.argtypes = [PTR, ULL, PTR, ULL, PTR, C.POINTER(ULL)]
    return lib, {n: int(getattr(lib, f"kem_get_{n}_len_bytes")()) for n in ("pk", "sk", "ct", "ss")}


def dkem(source, vectors, expect_fixed):
    lib, sizes = kem(source / "kem-13/lib/libDKEM-512.so")
    pairs = re.findall(r'\{\s*"([0-9A-F]{96})",\s*"([0-9A-F]{128})"\s*\}', vectors.read_text())
    assert len(pairs) == 12
    passed = 0
    for seed, expected in pairs:
        assert lib.ngcc_seed(array(bytes.fromhex(seed)), 48) == 0
        pk, sk, ct, ss, recv = [(U8 * sizes[n])() for n in ("pk", "sk", "ct", "ss", "ss")]
        length = ULL()
        assert lib.kem_keygen(pk, C.byref(length), sk, C.byref(length)) == 0
        assert lib.kem_enc(pk, sizes["pk"], ss, C.byref(length), ct, C.byref(length)) == 0
        assert lib.kem_dec(sk, sizes["sk"], ct, sizes["ct"], recv, C.byref(length)) == 0
        passed += bytes(ss) == bytes(recv) == bytes.fromhex(expected)
    assert passed == (12 if expect_fixed else 0), f"NTT vectors passed {passed}/12"
    checks = 0
    if expect_fixed:
        for param in (128, 256, 512):
            lib, sizes = kem(source / f"kem-13/lib/libDKEM-{param}.so")
            pk, sk, ct, ss = [(U8 * sizes[n])() for n in ("pk", "sk", "ct", "ss")]
            length = ULL()
            for field in ("pk", "sk", "ct"):
                n = sizes[field]
                for bad_len in (0, n - 1, n // 2, n + 1):
                    # One-byte allocation ensures the length rejection precedes data access.
                    bad = (U8 * 1)()
                    if field == "pk":
                        rc = lib.kem_enc(bad, bad_len, ss, C.byref(length), ct, C.byref(length))
                    elif field == "sk":
                        rc = lib.kem_dec(bad, bad_len, ct, sizes["ct"], ss, C.byref(length))
                    else:
                        rc = lib.kem_dec(sk, sizes["sk"], bad, bad_len, ss, C.byref(length))
                    assert rc == -2, (param, field, bad_len, rc)
                    checks += 1
    return {"regression": "DKEM-512 author NTT vectors", "passed": passed, "total": 12,
            "expected_fixed": expect_fixed, "length_rejections": checks}


def zc(source, expect_fixed):
    path = source / "hash-31/reproduce_cross_domain.py"
    spec = importlib.util.spec_from_file_location("zc_reproduction", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    middle = module.MIDDLE
    first, final = (13).to_bytes(4, "little") + bytes(84), bytes(87) + b"\x07"
    m768 = first + bytes(88) + final[:87] + b"\x00"
    m512 = first + bytes(32) + bytes(88) + bytes(32) + final + middle[:31] + bytes([middle[-1] & 0xF0])
    a, b = module.crypt_hash(512, m512, 2876), module.crypt_hash(768, m768, 2108)
    assert (a[:8] != b[:8]) == expect_fixed
    return {"regression": "ZC-DMC published cross-instance witness", "expected_fixed": expect_fixed,
            "512_first_block": a[:8].hex(), "768_first_block": b[:8].hex(),
            "relation_removed": a[:8] != b[:8]}


def sqi(source):
    rows = []
    for path in sorted((source / "sign-25/lib").glob("*.so")):
        lib = C.CDLL(str(path))
        lib.ngcc_seed.argtypes = [PTR, ULL]
        lib.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
        lib.sig_sign.argtypes = [PTR, ULL, PTR, ULL, PTR, C.POINTER(ULL)]
        lib.sig_verify.argtypes = [PTR, ULL, PTR, ULL, PTR, ULL]
        for n in ("pk", "sk", "sn"):
            getattr(lib, f"sig_get_{n}_len_bytes").restype = ULL
        pl, sl, nl = [int(getattr(lib, f"sig_get_{n}_len_bytes")()) for n in ("pk", "sk", "sn")]
        pk, sk, sig = (U8 * pl)(), (U8 * sl)(), (U8 * nl)()
        m, target = array(bytes(range(32))), array(bytes([0x80]) + bytes(range(1, 32)))
        length = ULL()
        assert lib.ngcc_seed(array(hashlib.sha384(b"PQForge SQI forum regression").digest()), 48) == 0
        assert lib.sig_keygen(pk, C.byref(length), sk, C.byref(length)) == 0
        assert lib.sig_sign(sk, sl, m, 32, sig, C.byref(length)) == 0
        assert lib.sig_verify(pk, pl, sig, nl, m, 32) == 0
        other = lib.sig_verify(pk, pl, sig, nl, target, 32)
        assert lib.sig_verify(pk, pl, sig, nl, m, 32) == 0
        zero = lib.sig_verify(pk, pl, (U8 * nl)(), nl, target, 32)
        assert other != 0 and zero != 0, (path.name, other, zero)
        rejected = 0
        for bad_len in (0, nl - 1, nl // 2, nl + 1):
            assert lib.sig_verify(pk, pl, (U8 * 1)(), bad_len, m, 32) == -2
            rejected += 1
        for bad_len in (0, pl - 1, pl // 2, pl + 1):
            assert lib.sig_verify((U8 * 1)(), bad_len, sig, nl, m, 32) == -2
            rejected += 1
        rows.append({"module": path.name, "honest": 0, "primed_other_message": other,
                     "primed_zero": zero, "length_rejections": rejected})
        print(path.name, "primed negative controls PASS", flush=True)
    return {"regression": "SQIsign2D2 primed verifier controls", "modules": rows}


def phoenix(source):
    rows = []
    for level in ("384f", "384s", "512f", "512s"):
        path = source / f"sign-19/lib/libPhoenix-SM3-{level}.so"
        lib = C.CDLL(str(path))
        lib.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
        lib.sig_sign.argtypes = [PTR, ULL, PTR, ULL, PTR, C.POINTER(ULL)]
        lib.sig_verify.argtypes = [PTR, ULL, PTR, ULL, PTR, ULL]
        for n in ("pk", "sk", "sn"):
            getattr(lib, f"sig_get_{n}_len_bytes").restype = ULL
        pl, sl, nl = [int(getattr(lib, f"sig_get_{n}_len_bytes")()) for n in ("pk", "sk", "sn")]
        # One-byte buffers verify rejection before any key/signature processing.
        tiny, length = (U8 * 1)(), ULL()
        codes = [lib.sig_keygen(tiny, C.byref(length), tiny, C.byref(length)),
                 lib.sig_sign(tiny, sl, tiny, 1, tiny, C.byref(length)),
                 lib.sig_verify(tiny, pl, tiny, nl, tiny, 1)]
        assert codes == [-4, -4, -4], (path.name, codes)
        rows.append({"module": path.name, "api_codes": codes,
                     "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    return {"regression": "Phoenix reference SM3 digest-capacity guard",
            "operation_rejections": 12, "modules": rows}


def galas(source):
    paths = sorted((source / "sign-12/lib").glob("*.so"))
    assert len(paths) == 8
    rows = []
    seed = hashlib.sha384(b"PQForge Galas caller RNG regression").digest()
    other_seed = hashlib.sha384(b"PQForge Galas independent RNG regression").digest()
    for path in paths:
        lib = C.CDLL(str(path))
        lib.ngcc_seed.argtypes = [PTR, ULL]
        lib.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
        for name in ("pk", "sk"):
            getattr(lib, f"sig_get_{name}_len_bytes").restype = ULL
        pl, sl = [int(getattr(lib, f"sig_get_{name}_len_bytes")()) for name in ("pk", "sk")]

        def keygen():
            pk, sk, pn, sn = (U8 * pl)(), (U8 * sl)(), ULL(), ULL()
            assert lib.sig_keygen(pk, C.byref(pn), sk, C.byref(sn)) == 0
            assert (pn.value, sn.value) == (pl, sl)
            return bytes(pk), bytes(sk)

        assert lib.ngcc_seed(array(seed), len(seed)) == 0
        first, next_key = keygen(), keygen()
        assert first != next_key, path.name
        assert lib.ngcc_seed(array(seed), len(seed)) == 0
        assert keygen() == first, path.name
        assert lib.ngcc_seed(array(other_seed), len(other_seed)) == 0
        assert keygen() != first, path.name
        rows.append({"module": path.name, "stream_advances": True, "reseed_replays": True,
                     "different_seed_changes_key": True,
                     "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        print(path.name, "caller-seeded RNG controls PASS", flush=True)
    return {"regression": "Galas key generation uses caller-seeded RNG stream", "modules": rows}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--dkem-vectors", type=Path)
    p.add_argument("--only", nargs="+", choices=["dkem", "zc", "sqi", "phoenix", "galas"], required=True)
    p.add_argument("--baseline", action="store_true")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    results = []
    for name in a.only:
        if name == "dkem":
            if a.dkem_vectors is None:
                p.error("--dkem-vectors is required for dkem")
            row = dkem(a.source, a.dkem_vectors, not a.baseline)
        elif name == "zc":
            row = zc(a.source, not a.baseline)
        elif name == "phoenix":
            row = phoenix(a.source)
        elif name == "galas":
            row = galas(a.source)
        else:
            row = sqi(a.source)
        results.append(row)
        print(json.dumps(row), flush=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
