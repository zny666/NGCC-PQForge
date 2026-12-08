# C-Multi-UR-AG (kem-10) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: CMultiURAG-128 = 38.6×, CMultiURAG-256 = 55.7×, CMultiURAG-512 = 21.1×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-10/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 145 members, 2.2MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/urag-1/`, board k3-p212 `~/pqf-rva23-archive/urag-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| CMultiURAG-128 | pass | 38.6× | target |
| CMultiURAG-256 | pass | 55.7× | target |
| CMultiURAG-512 | pass | 21.1× | target |

## Components and Conclusions

- **GF(2^m) field multiplication**: reference bit-serial `rbc_elt_ur_mul` (rebuilding a 64-entry shift table each time, 79/127/181 rounds) → zvbc hardware carry-less multiplication `pqf_clmul_acc` (shared `_shared/gf2/clmul.S`). m=79/127/181 (2/2/3 limbs).
- q-polynomial operations (qpoly) and matrices (rbc_mat) are built on field multiplication and automatically benefit from faster field multiplication without separate optimization.
- reduce/inversion schedule/nth_root/sampling/serialization ABI retain the reference verbatim.
- Differential tests: 3 fields × 500 runs × 5 operations, 7500 bit-for-bit matches.
