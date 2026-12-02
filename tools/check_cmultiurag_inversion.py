#!/usr/bin/env python3
"""Check CMultiURAG field inversion identities, including aliased operands."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    results = []
    for profile, words in ((128, 2), (256, 2), (512, 3)):
        path = a.source / f"kem-10/lib/libCMultiURAG-{profile}.so"
        lib = ctypes.CDLL(str(path.resolve()))
        element = ctypes.c_uint64 * words
        pointer = ctypes.POINTER(ctypes.c_uint64)
        for name, count in (("rbc_elt_inv", 2), ("rbc_elt_mul", 3)):
            function = getattr(lib, name)
            function.argtypes = [pointer] * count
            function.restype = None
        lib.rbc_field_init.argtypes = []
        lib.rbc_field_init.restype = None
        lib.rbc_field_init()
        separate_failures = alias_failures = 0
        for value in range(1, 33):
            original = element(value)
            inverse = element()
            aliased = element(value)
            product = element()
            lib.rbc_elt_inv(inverse, original)
            lib.rbc_elt_mul(product, original, inverse)
            separate_failures += list(product) != [1] + [0] * (words - 1)
            lib.rbc_elt_inv(aliased, aliased)
            lib.rbc_elt_mul(product, original, aliased)
            alias_failures += (list(aliased) != list(inverse) or
                               list(product) != [1] + [0] * (words - 1))
        row = {"profile": profile, "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
               "inputs": 32, "separate_operand_failures": separate_failures,
               "aliased_operand_failures": alias_failures,
               "status": "FAIL" if separate_failures or alias_failures else "PASS"}
        results.append(row)
        print(f"CMultiURAG-{profile}: separate failures={separate_failures}, "
              f"aliased failures={alias_failures}", flush=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"results": results}, indent=2) + "\n")
    raise SystemExit(any(row["status"] != "PASS" for row in results))


if __name__ == "__main__":
    main()
