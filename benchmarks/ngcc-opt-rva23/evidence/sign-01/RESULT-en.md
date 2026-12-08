# Aigis-Sig+ (sign-01) RVA23 Optimization Evidence

[中文](<RESULT.md>)

- **Decision**: PROMOTE (3/3 parameter sets meet the threshold, 2.65–3.06×, complete KATs).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/sign-01/`).
- **Measured platform**: SpacemiT K3, VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks.
- **Archive**: complete evidence bundle, 148 members, 892467 bytes, sha256 `0201da556bd62e10f6862cad5fa321bb71075e4490a2fecea33d52c6192b9eb0`. Stored in a cache outside the workspace under the ≤100KB/algorithm policy: host `~/pqforge-evidence-cache/rva23/sign-01/`, board `~/pqf-rva23-archive/aigis-sig-1/`.

## Notes

3/3 parameter sets meet the threshold (2.65–3.06×, complete KATs). Components: shared hardware SM3 (auxfunc+drng) + malloc-free chained pseudoXOF + RVV 32-bit NTT/invNTT (q=4171777, SEW=32 vmulh borrow-based Montgomery, cross-block vectorization for small layers, 200 differential rounds including the 2^25 range match bit for bit).

See the [optimization notes](../../../../docs/en/optimization.md#rva23-and-k3) for K3 platform constraints; shared kernels are in `vendor/ngcc-opt-rva23/_shared/`.
