# DKEM (kem-13) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: partial PROMOTE (1/3 parameter sets meets the threshold: DKEM-512 = 3.01× pass; DKEM-128 = 2.17×, DKEM-256 = 2.27× reported as measured, below_target; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-13/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 149 members, 0.57MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/dkem-1/`, board k3-p213 `~/pqf-rva23-archive/dkem-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| DKEM-128 | pass | 2.17× | below_target |
| DKEM-256 | pass | 2.27× | below_target |
| DKEM-512 | pass | 3.01× | pass |

## Components and Conclusions

- **Hardware SM3 (main gain)**: software SM3 accounts for ~65% of end-to-end time (auxfunc.c/drng.c static sm3_bit_compress, NGCC variant) → shared K3 hardware SM3 (5.6×).
- **Ding NTT**: Montgomery borrow trick + Barrett inverse NTT; DKEM-512 (q=7681) adds full-array Barrett after forward len=64/8 layers (`_br` variant). NTT alone gives only ~1.05× (SM3 dominates).
- Differential tests: 2 modes × 300 × 2 transforms, all bit-for-bit identical.
- **128/256 below_target**: after hardware SM3 + NTT, remaining time is spread across poly addition/subtraction/reduction, sampling, packing, and similar overhead (basemul only ~2%); there is no single hotspot to reduce. Results are reported as measured.
