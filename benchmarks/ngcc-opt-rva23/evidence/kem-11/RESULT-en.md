# COMPASS-KEM (kem-11) RVA23 Optimization Evidence

[中文](<RESULT.md>)

- **Decision**: PROMOTE (4/4 parameter sets meet the threshold, 2.73–3.28×, complete KATs).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-11/`).
- **Measured platform**: SpacemiT K3, VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks.
- **Archive**: complete evidence bundle, 163 members, 661291 bytes, sha256 `049ef332f62cd725b3cfbb7238e2983eabe79449ff197742c70a9583b83fe895`. Stored in a cache outside the workspace under the ≤100KB/algorithm policy: host `~/pqforge-evidence-cache/rva23/kem-11/`, board `~/pqf-rva23-archive/compass-kem-1/`.

## Notes

4/4 parameter sets meet the threshold (2.73–3.28×, complete KATs). Shared hardware SM3 (auxfunc+drng) alone meets every target.

See the [optimization notes](../../../../docs/en/optimization.md#rva23-and-k3) for K3 platform constraints; shared kernels are in `vendor/ngcc-opt-rva23/_shared/`.
