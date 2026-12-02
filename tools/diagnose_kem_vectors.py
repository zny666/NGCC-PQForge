#!/usr/bin/env python3
"""Compare KEM fields with independent vectors, emitting only statistics."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

from check_ngcc_signature_vectors import records
from test_ngcc_forum import U8, ULL, PTR, array, kem


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--module", type=Path, required=True)
    p.add_argument("--vector", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    before = {"module_sha256": sha(a.module), "vector_sha256": sha(a.vector)}
    lib, api_sizes = kem(a.module)
    sizes = tuple(api_sizes[key] for key in ("pk", "sk", "ct", "ss"))
    lib.ngcc_seed.argtypes = [PTR, ULL]
    pl, sl, cl, nl = sizes
    rows = []
    for record in records(a.vector):
        data = {key: bytes.fromhex(record[key]) for key in ("Seed", "PK", "SK", "CT", "SS")}
        if any(int(record[key + "_Len"]) != len(value) for key, value in data.items()):
            raise ValueError("vector field length differs from declared length")
        if tuple(len(data[key]) for key in ("PK", "SK", "CT", "SS")) != sizes:
            raise ValueError("vector parameter sizes differ from module API")
        pk, sk, ct, ss = [(U8 * size)() for size in sizes]
        lengths = [ULL() for _ in sizes]
        if lib.ngcc_seed(array(data["Seed"]), len(data["Seed"])):
            raise RuntimeError("module seed failed")
        keygen = lib.kem_keygen(pk, C.byref(lengths[0]), sk, C.byref(lengths[1]))
        enc = lib.kem_enc(pk, pl, ss, C.byref(lengths[3]), ct, C.byref(lengths[2]))
        if tuple(length.value for length in lengths) != sizes:
            raise RuntimeError("module output lengths differ from API")
        got = {"PK": bytes(pk), "SK": bytes(sk), "CT": bytes(ct), "SS": bytes(ss)}
        differences = {key: sum(x != y for x, y in zip(value, data[key]))
                       for key, value in got.items()}
        decoded = (U8 * nl)()
        length = ULL()
        dec = lib.kem_dec(array(data["SK"]), sl, array(data["CT"]), cl,
                          decoded, C.byref(length))
        rows.append({"count": int(record["Count"]), "keygen_exit": keygen,
                     "encaps_exit": enc, "reference_decaps_exit": dec,
                     "different_bytes": differences,
                     "reference_secret_matches": length.value == nl and bytes(decoded) == data["SS"]})
    if before != {"module_sha256": sha(a.module), "vector_sha256": sha(a.vector)}:
        raise RuntimeError("input evidence changed during replay")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({**before, "records": rows}, indent=2) + "\n")
    print(json.dumps({"parameters": a.module.stem, "records": len(rows),
                      "matching_records": sum(not any(r["different_bytes"].values()) for r in rows),
                      "first_record": rows[0]}))


if __name__ == "__main__":
    main()
