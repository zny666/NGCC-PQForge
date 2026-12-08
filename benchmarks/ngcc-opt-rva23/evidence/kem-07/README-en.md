# BRQC (kem-07) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: BRQC-128 = 74.6×, BRQC-256 = 24.4×, BRQC-512 = 58.6×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-07/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks; no other compute load on the board.
- **Archive**: complete evidence bundle, 145 members, 1.1MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/brqc-1/`, board k3-p212 `~/pqf-rva23-archive/brqc-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| BRQC-128 | pass | 74.6× | target |
| BRQC-256 | pass | 24.4× | target |
| BRQC-512 | pass | 58.6× | target |

## Components and Conclusions

- **GF(2^m) field multiplication**: reference `rbc_elt_ur_mul` bit-serial shift-XOR (precomputing 64 shifted copies, O(M·SIZE)) → zvbc hardware carry-less multiplication `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, 64×64→128); `pqf_mul_raw` uses SIZE² clmul operations and `pqf_sqr_raw` uses SIZE (cross terms cancel in characteristic 2). m=127/163/229, SIZE=2/3/4.
- **Inversion**: reference naive (M-2)-step square-and-multiply chain → Itoh-Tsujii addition chain (O(log M) multiplications).
- Sparse-modulus folding (pqf_reduce) and all serialization/sampling/comparison ABIs preserve reference semantics verbatim; one generic glue layer selects the field size from the parameter-specific rbc_elt.h.
- Differential verification: 3 fields × 500 runs × 5 operations (mul/ur_mul/sqr/inv/reduce), 7500 bit-for-bit matches.
- Exceeds the same AArch64 candidate (36×): zvbc hardware clmul + Itoh-Tsujii.
