#!/usr/bin/env python3
"""Validate CTL Darwin controls without exposing keys or ciphertexts."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

from test_ngcc_forum import U8, ULL, array, kem


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    rows = []
    paths = sorted((a.source / "kem-12/lib").glob("*.so"))
    if len(paths) != 3:
        p.error("expected three CTL parameter modules")
    for path in paths:
        lib, sizes = kem(path)
        pk, sk, ct, ss, received = [(U8 * sizes[n])() for n in ("pk", "sk", "ct", "ss", "ss")]
        lengths = {n: ULL() for n in ("pk", "sk", "ct", "ss")}
        seed = hashlib.sha384(b"PQForge CTL Darwin correctness control").digest()
        assert lib.ngcc_seed(array(seed), len(seed)) == 0
        assert lib.kem_keygen(pk, C.byref(lengths["pk"]), sk, C.byref(lengths["sk"])) == 0
        assert (lengths["pk"].value, lengths["sk"].value) == (sizes["pk"], sizes["sk"])
        assert lib.kem_enc(pk, sizes["pk"], ss, C.byref(lengths["ss"]), ct, C.byref(lengths["ct"])) == 0
        assert (lengths["ss"].value, lengths["ct"].value) == (sizes["ss"], sizes["ct"])
        assert lib.kem_dec(sk, sizes["sk"], ct, sizes["ct"], received, C.byref(lengths["ss"])) == 0
        assert bytes(ss) == bytes(received)
        original = bytes(ct)
        # KEMs may explicitly reject or implicitly derive a different secret.
        controls = []
        for position in (0, sizes["ct"] // 2, sizes["ct"] - 1):
            ct[:] = original
            ct[position] ^= 1
            received[:] = bytes(sizes["ss"])
            rc = lib.kem_dec(sk, sizes["sk"], ct, sizes["ct"], received, C.byref(lengths["ss"]))
            assert rc != 0 or bytes(received) != bytes(ss), "changed ciphertext recovered original secret"
            controls.append({"position": position, "return_code": rc, "original_secret_not_recovered": True})
        ct[:] = original
        rejected = []
        for field in ("pk", "sk", "ct"):
            for bad_length in (0, sizes[field] // 2, sizes[field] - 1, sizes[field] + 1):
                tiny = (U8 * 1)()
                if field == "pk":
                    rc = lib.kem_enc(tiny, bad_length, received, C.byref(lengths["ss"]), ct, C.byref(lengths["ct"]))
                elif field == "sk":
                    rc = lib.kem_dec(tiny, bad_length, ct, sizes["ct"], received, C.byref(lengths["ss"]))
                else:
                    rc = lib.kem_dec(sk, sizes["sk"], tiny, bad_length, received, C.byref(lengths["ss"]))
                assert rc != 0, (path.name, field, bad_length, rc)
                rejected.append({"field": field, "length": bad_length, "return_code": rc})
        rows.append({"module": path.name, "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                     "status": "PASS", "honest_flow": "PASS", "changed_ciphertexts": controls,
                     "invalid_length_rejections": len(rejected), "length_controls": rejected})
        print(f"{path.name}: honest, changed ciphertext and length controls PASS", flush=True)
    runtime = []
    for path in (Path("/opt/homebrew/opt/mpfr/lib/libmpfr.6.dylib"),
                 Path("/opt/homebrew/opt/gmp/lib/libgmp.10.dylib")):
        runtime.append({"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"schema": 1, "modules": rows, "runtime_libraries": runtime},
                                   indent=2) + "\n")


if __name__ == "__main__":
    main()
