#!/usr/bin/env python3
"""Compare NEV-2048 private-key hash fields with candidate hash backends."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

from check_ngcc_signature_vectors import records
from test_ngcc_forum import PTR, U8, ULL, array


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    results = []
    for module in sorted((a.source / "kem-25/lib").glob("libNEV_2048_*_ICCS.so")):
        instance = module.stem.removeprefix("lib")
        matches = list(a.vectors.rglob(f"KAT_KEM_{instance}.txt"))
        if len(matches) != 1:
            raise ValueError("expected one vector per NEV-2048 instance")
        vector = matches[0]
        lib = C.CDLL(str(module))
        for name in ("pseudohash", "sm3hash"):
            getattr(lib, name).argtypes = [C.c_int, PTR, ULL, PTR]
            getattr(lib, name).restype = C.c_int
        lib.pseudoXOF.argtypes = [ULL, PTR, ULL, PTR]
        lib.pseudoXOF.restype = C.c_int
        lib.kem_get_ss_len_bytes.restype = ULL
        lib.kem_get_pk_len_bytes.restype = ULL
        lib.kem_get_sk_len_bytes.restype = ULL
        if lib.kem_get_ss_len_bytes() != 64:
            raise ValueError("diagnostic requires a 64-byte NEV shared secret")
        counts = {name: 0 for name in ("pseudohash512", "pseudoXOF512", "sha3_512",
                                      "shake256_64", "sm3_repeated")}
        preceding_counts = dict.fromkeys(counts, 0)
        size_counts = {}
        count = 0
        for row in records(vector):
            pk, sk = bytes.fromhex(row["PK"]), bytes.fromhex(row["SK"])
            if len(pk) != lib.kem_get_pk_len_bytes() or len(sk) < 128:
                raise ValueError("vector public key size differs or private key is too short")
            shape = f"{len(pk)},{len(sk)}"
            size_counts[shape] = size_counts.get(shape, 0) + 1
            expected = sk[-64:]
            # All supplied inputs remain private to this process.
            outputs = {}
            for name, function in (("pseudohash512", lib.pseudohash),
                                   ("pseudoXOF512", lib.pseudoXOF)):
                output = (U8 * 64)()
                if function(512, array(pk), len(pk) * 8, output):
                    raise RuntimeError("hash diagnostic primitive failed")
                outputs[name] = bytes(output)
            sm3 = (U8 * 32)()
            if lib.sm3hash(256, array(pk), len(pk) * 8, sm3):
                raise RuntimeError("SM3 diagnostic failed")
            outputs.update(sha3_512=hashlib.sha3_512(pk).digest(),
                           shake256_64=hashlib.shake_256(pk).digest(64),
                           sm3_repeated=bytes(sm3) * 2)
            for name, value in outputs.items():
                counts[name] += value == expected
                preceding_counts[name] += value == sk[-128:-64]
            count += 1
        if count != 10:
            raise ValueError("expected all ten author records")
        results.append({"instance": instance, "records": count,
                        "private_key_public_hash_matches": counts,
                        "preceding_64_bytes_hash_matches": preceding_counts,
                        "module_key_sizes": {
                            "pk": lib.kem_get_pk_len_bytes(),
                            "sk": lib.kem_get_sk_len_bytes()},
                        "vector_key_size_counts": size_counts,
                        "hash_positions": "last 64 and preceding 64 vector bytes; layout not assumed",
                        "module_sha256": hashlib.sha256(module.read_bytes()).hexdigest(),
                        "vector_sha256": hashlib.sha256(vector.read_bytes()).hexdigest()})
    if len(results) != 4:
        raise ValueError("expected exactly four NEV-2048 modules")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"scope": "hash-field diagnostic only",
                                    "results": results}, indent=2) + "\n")
    print(json.dumps(results))


if __name__ == "__main__":
    main()
