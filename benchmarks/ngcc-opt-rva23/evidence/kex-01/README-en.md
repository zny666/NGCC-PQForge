# ADKEX (kex-01) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: partial PROMOTE (1/3 parameter sets meets the threshold: ADKEX-512 = 3.05× pass; ADKEX-128 = 2.26×, ADKEX-256 = 2.39× reported as measured, below_target; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kex-01/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 149 members, 0.8MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/adkex-1/`, board k3-p213 `~/pqf-rva23-archive/adkex-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| ADKEX-128 | pass | 2.26× | below_target |
| ADKEX-256 | pass | 2.39× | below_target |
| ADKEX-512 | pass | 3.05× | pass |

## Components and Conclusions

- Shares its code base with DKEM: hardware SM3 (main gain, ~65% software SM3 → shared K3 hardware SM3) + Ding NTT (Montgomery + Barrett).
- ADKEX-512 has no intermediate Barrett in the forward transform (unlike DKEM-512), using `pqf_dke_ntt_512_7681`.
- Differential tests: 2 modes × 300 × 2 transforms, all bit-for-bit identical.
- 128/256 below_target: remaining time is spread across poly/sampling/packing, with no single hotspot to reduce.
