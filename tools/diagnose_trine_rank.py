#!/usr/bin/env python3
"""Measure TRINE rank-search progress with public synthetic inputs only."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import time


class ICCSXOF(C.Structure):
    _fields_ = [
        ("input", C.c_void_p), ("input_len", C.c_size_t),
        ("input_capacity", C.c_size_t), ("output_cache", C.c_void_p),
        ("output_capacity", C.c_size_t), ("output_offset", C.c_size_t),
        ("finalized", C.c_int), ("failed", C.c_int),
    ]


def diagnose(module, n, seed_bytes, samples):
    before = hashlib.sha256(module.read_bytes()).hexdigest()
    lib = C.CDLL(str(module))
    fq = C.c_uint16
    fp = C.POINTER(fq)

    def bind(name, arguments, result=C.c_int):
        function = getattr(lib, name)
        function.argtypes, function.restype = arguments, result
        return function

    flags = bind("ngcc_build_flags", [], C.c_char_p)().decode()
    # ngcc_build_flags records common CFLAGS; per-module DEFS are separate.
    # The ICCS build exports pseudoXOF and omits SHA3 state functions.
    iccs_exports = hasattr(lib, "pseudoXOF") and not hasattr(lib, "shake256_init")
    if "-DUSE_SHA3" in flags or not iccs_exports:
        raise ValueError("the diagnostic requires the ICCS XOF state layout")
    inverse = bind("GF_inv", [fq], fq)
    expand = bind("trine_expand_base_form", [fp, C.c_void_p, C.c_int])
    phi = bind("triform_phi_u", [fp, fp, fp, C.c_int], None)
    rank = bind("pmod_mat_rank_vartime", [fp, C.c_int])
    canonical = bind("canonical_form_vartime", [fp, fp, fp, C.c_int])
    init = bind("trine_xof_init", [C.POINTER(ICCSXOF)])
    absorb = bind("trine_xof_absorb", [C.POINTER(ICCSXOF), C.c_void_p, C.c_size_t])
    finalize = bind("trine_xof_finalize", [C.POINTER(ICCSXOF)])
    release = bind("trine_xof_release", [C.POINTER(ICCSXOF)], None)
    sample = bind("rnd_GF", [fp, C.POINTER(ICCSXOF)])
    # These modules use the ICCS state layout verified against hashkdf.h.
    # Fixed sizes prevent accidentally binding an unrelated parameter module.
    pk_size = bind("sig_get_pk_len_bytes", [], C.c_uint64)()
    expected_pk_size = seed_bytes + (n ** 3 * 12 + 7) // 8
    if pk_size != expected_pk_size:
        raise ValueError("expected the ICCS Balanced module with the requested dimensions")

    result = {
        "module": str(module), "module_sha256": before, "n": n, "q": 4093,
        "samples": samples, "input_kind": "fixed-public-synthetic-seed",
        "build_flags": flags,
        "backend_evidence": "pseudoXOF export present; shake256_init export absent",
        "inverse_identity_failures": sum(
            value * inverse(value) % 4093 != 1 for value in range(1, 4093)),
    }
    form = (fq * (n ** 3))()
    matrix = (fq * (n * n))()
    candidate = (fq * n)()
    output = (fq * (n ** 3))()
    public_seed = bytes((i * 17 + 11) % 256 for i in range(seed_bytes))
    started = time.monotonic()
    if expand(form, public_seed, n):
        raise RuntimeError("public form expansion failed")
    result["expansion_seconds"] = time.monotonic() - started
    state = ICCSXOF()
    seed = b"PQForge public TRINE rank diagnostic v1"
    if init(C.byref(state)):
        raise RuntimeError("XOF initialization failed")
    histogram = {}
    contraction_failures = canonical_successes = canonical_failures = 0
    first_corank_one = None
    started = time.monotonic()
    try:
        if absorb(C.byref(state), seed, len(seed)) or finalize(C.byref(state)):
            raise RuntimeError("XOF setup failed")
        for attempt in range(samples):
            for i in range(n):
                ptr = C.cast(C.byref(candidate, i * C.sizeof(fq)), fp)
                if sample(ptr, C.byref(state)):
                    raise RuntimeError("field sampling failed")
            phi(matrix, form, candidate, n)
            if attempt < 4:
                for column, row in ((0, 0), (n - 1, n - 1), (n // 2, n // 2)):
                    independent = sum(
                        form[column * n * n + k * n + row] * candidate[k]
                        for k in range(n)) % 4093
                    contraction_failures += matrix[row * n + column] != independent
            observed = rank(matrix, n)
            histogram[observed] = histogram.get(observed, 0) + 1
            if observed == n - 1:
                if first_corank_one is None:
                    first_corank_one = attempt + 1
                if canonical(output, form, candidate, n):
                    canonical_failures += 1
                else:
                    canonical_successes += 1
        result.update(
            rank_histogram=histogram, first_corank_one_attempt=first_corank_one,
            contraction_identity_failures=contraction_failures,
            canonical_successes=canonical_successes,
            canonical_failures=canonical_failures,
            sampling_and_algebra_seconds=time.monotonic() - started,
            xof_bytes_consumed=state.output_offset,
        )
    finally:
        release(C.byref(state))
    if hashlib.sha256(module.read_bytes()).hexdigest() != before:
        raise RuntimeError("diagnostic module changed during execution")
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--samples", type=int, default=16384)
    a = p.parse_args()
    if a.samples < 1 or a.output.exists():
        p.error("provide positive samples and a fresh output path")
    rows = []
    for strength, n, seed_bytes in ((128, 22, 32), (256, 40, 64), (512, 81, 128)):
        module = (a.source / "sign-30/lib" / f"libTRINE-{strength}-Balanced.so").resolve()
        row = diagnose(module, n, seed_bytes, a.samples)
        rows.append(row)
        print(json.dumps(row), flush=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({
        "scope": "Public synthetic algebra diagnostics; no full API or KAT pass claim",
        "records": rows,
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
