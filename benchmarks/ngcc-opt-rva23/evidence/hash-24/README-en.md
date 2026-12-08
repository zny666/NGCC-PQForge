# QuantaSylva (hash-24) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (3/3 at target: QSH-512 = 5.92×, QSH-768 = 6.38×, QSH-1024 = 6.23×; KATs passed). Three steps: w=32 -> e32 zvbb vror.vi (2.12->2.67×); apply_plane vrgather m8 -> literal unroll (2.67->4.1×); -> disjoint-cycle in-place moves (4.1->6×).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-24/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 147 members, 5.3MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/qsh-1/`, board k3-p213 `~/pqf-rva23-archive/qsh-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| QSH-512 | pass | 5.92× | target |
| QSH-768 | pass | 6.38× | target |
| QSH-1024 | pass | 6.23× | target |

## Components and Conclusions

- **G_along (ChaCha-style ARX quarter-round)**: 16 quadruples in parallel. axis0 uses contiguous 16-word blocks (a=s[0..15]…); axis1 uses stride-4 words. w=64 uses e64 m4 + `vror.vi`; w=32 values occupy the low 32 bits of uint64, using e64 loads + shift rotations (vsll/vsrl/vor) + masks.
- **apply_plane (word permutation)**: `vrgather.vv`. With e64 m8 at VLEN=256, VLMAX=32; the permutation preserves the low/high 32-word halves, so gathers use two 32-word blocks (subtracting 32 from high-half indices).
- E3/R3/F3 and sponge/padding retain the reference verbatim.
- Differential tests: 3 parameter sets × 150 runs (including non-byte-aligned bit lengths), 450 bit-for-bit matches.
- **Cumulative gain**: w=32 e32 vror.vi + apply_plane disjoint-cycle in-place moves (avoid large-vl vrgather and stack round-trip) lift QSH-512 from 2.12× to 5.92× target.
