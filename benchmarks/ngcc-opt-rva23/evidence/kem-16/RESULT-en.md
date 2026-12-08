# HARE (kem-16) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (4/4 parameter sets meet the threshold: HARE-128-kr = 3.46× pass, 256-kr = 3.66×, 384-kr = 5.32×, 512-kr = 4.97× target; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-16/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 162 members, 2.2MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/hare-1/`, board k3-p213 `~/pqf-rva23-archive/hare-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| HARE-128-kr | pass | 3.46× | pass |
| HARE-256-kr | pass | 3.66× | target |
| HARE-384-kr | pass | 5.32× | target |
| HARE-512-kr | pass | 4.97× | target |

## Components and Conclusions

- **GF(2)[x] polynomial multiplication**: shared hare_core/ref/gf2x.c, bit-serial schoolbook base case (16-word threshold) → zvbc carry-less multiply-accumulate `pqf_clmul_acc` (shared `_shared/gf2/clmul.S`); Karatsuba recursion and modular reduction retain the reference verbatim.
- Differential tests: 4 parameter sets × 40 random full-word polynomial vect_mul runs, all bit-for-bit identical (VEC_N_SIZE_64 = 327/819/1639/2719).
