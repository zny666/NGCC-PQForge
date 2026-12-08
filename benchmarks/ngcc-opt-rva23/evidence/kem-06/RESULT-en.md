# BRA (kem-06) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: BRA-128 = 33.4×, BRA-256 = 42.8×, BRA-512 = 62.0×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-06/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 145 members, 0.88MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/bra-1/`, board k3-p213 `~/pqf-rva23-archive/bra-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| BRA-128 | pass | 33.4× | target |
| BRA-256 | pass | 42.8× | target |
| BRA-512 | pass | 62.0× | target |

## Components and Conclusions

- **GF(2^m) field multiplication**: reference bit-serial shift-XOR `rbc_elt_ur_mul`/`ur_sqr` → zvbc hardware carry-less multiplication `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, shared `_shared/gf2/clmul.S`). m=67/83/127 (2 limbs each).
- Sparse-modulus folding in reduce, the inversion schedule (M-2 steps, now using fast multiplication), nth_root, and the sampling/serialization ABI retain the reference verbatim.
- Differential tests: 3 fields × 500 runs × 5 operations (mul/ur_mul/sqr/inv/reduce), 7500 bit-for-bit matches.
