# TriQ-KEX (kex-09) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (4/4 parameter sets target: TriQ-KEX-128 = 3.82×, 256 = 5.54×, 384 = 4.67×, 512 = 6.27×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kex-09/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 162 members, 8.5MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/triq-kex-1/`, board k3-p213 `~/pqf-rva23-archive/triq-kex-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| TriQ-KEX-128 | pass | 3.82× | target |
| TriQ-KEX-256 | pass | 5.54× | target |
| TriQ-KEX-384 | pass | 4.67× | target |
| TriQ-KEX-512 | pass | 6.27× | target |

## Components and Conclusions

- **GF(2)[x] polynomial multiplication**: shares gf2x.c with TriQ-KEM (verbatim identical). Bit-serial schoolbook base case (8-word threshold) → zvbc carry-less multiply-accumulate `pqf_clmul_acc` (shared `_shared/gf2/clmul.S`); Karatsuba recursion and modular reduction retain the reference verbatim.
- Differential tests: 4 parameter sets × 40 random full-word polynomial vect_mul runs, all bit-for-bit identical.
