# C Hash (hash-03) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (2/2 parameter sets target: CHash_512 = 5.47×, CHash_1024 = 5.49×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-03/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 128 members, 3.6MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/chash-1/`, board k3-p213 `~/pqf-rva23-archive/chash-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| CHash_512 | pass | 5.47× | target |
| CHash_1024 | pass | 5.49× | target |

## Components and Conclusions

- **Full-round nibble SPN vectorization** (e8): 16-entry SBOX vrgather (384 nibbles split into 3×128 blocks at m4); 9 row-mixing vxor operations (m2) + column constants; L/R linear transform across 6 rows×4 subrounds (T1=L^R rotl P1 vrgather, L^=T1, R=rotr1(R^T1), m1); round-constant injection.
- The reference uses a scalar nibble-by-nibble SPN (384 nibbles × 28 rounds); RVV e8 processes 128–256 nibbles per instruction, yielding substantial gains.
- Differential tests: 2 parameter sets × 150 runs (including non-byte-aligned bit lengths), 300 bit-for-bit matches.
