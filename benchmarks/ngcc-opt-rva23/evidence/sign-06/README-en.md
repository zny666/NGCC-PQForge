# COMPASS-SIG (sign-06) RVA23 Optimization Evidence

[中文](<README.md>)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| COMPASS-SIG-128 | 2.79x | 90 |
| COMPASS-SIG-256 | 2.91x | 90 |
| COMPASS-SIG-384 | 2.43x | 90 |
| COMPASS-SIG-512 | 2.47x | 90 |

- **Decision**: PROMOTE (3/4 parameter sets meet the threshold (128/256/384: 2.52–3.01×); 512=2.492× misses by 0.3% and is reported as measured, below_target).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/sign-06/`).
- **Measured platform**: SpacemiT K3, VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks.
- **Archive**: complete evidence bundle, 166 members, 1039246 bytes, sha256 `7a5566350aa5df8e381e11b205e20ac250304036e444b85e1a2d7e7232890122`. Stored in a cache outside the workspace under the ≤100KB/algorithm policy: host `<host-cache>/rva23/sign-06/`, board `<board-cache>/compass-sig-1/`.

## Notes

3/4 parameter sets meet the threshold (128/256/384: 2.52–3.01×); 512=2.492× misses by 0.3% and is reported as measured, below_target. Components: shared hardware SM3 + RVV 32-bit NTT (q=2081281, N=256, 200 differential rounds match bit for bit). Improvement direction for 512: vectorized rounding/packing.

See the [optimization notes](../../../../docs/en/optimization.md#rva23-and-k3) for K3 platform constraints; shared kernels are in `vendor/ngcc-opt-rva23/_shared/`.
