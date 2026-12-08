# TriQ-KEM (kem-37) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (4/4 parameter sets target: TriQ-KEM-128 = 4.12×, 256 = 5.84×, 384 = 6.20×, 512 = 6.38×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-37/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 162 members, 2.1MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/triq-1/`, board k3-p213 `~/pqf-rva23-archive/triq-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| TriQ-KEM-128 | pass | 4.12× | target |
| TriQ-KEM-256 | pass | 5.84× | target |
| TriQ-KEM-384 | pass | 6.20× | target |
| TriQ-KEM-512 | pass | 6.38× | target |

## Components and Conclusions

- **GF(2)[x] polynomial multiplication**: reference recursive Karatsuba (8-word threshold) + bit-serial schoolbook base case (64 bitwise shift-XORs per word). Only schoolbook is replaced with zvbc carry-less multiply-accumulate `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, shared `_shared/gf2/clmul.S`), reducing base-case work by 64×; Karatsuba recursion and modular reduction retain the reference verbatim.
- Speedups are lower than for gf2 field-multiplication candidates (BRA/kem-10) because the reference already uses Karatsuba to reduce the share of schoolbook work, but consistently meet the threshold.
- Differential tests: 4 parameter sets × 40 random full-word polynomial vect_mul runs, all bit-for-bit identical (VEC_N_SIZE_64 = 255/787/1526/2463).
