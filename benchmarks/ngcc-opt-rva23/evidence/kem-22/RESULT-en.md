# Mithril (kem-22) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (3/3 parameter sets pass: Mithril-128 = 3.08×, Mithril-256 = 3.11×, Mithril-512 = 3.16×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-22/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 146 members, 0.5MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/mithril-1/`, board k3-p213 `~/pqf-rva23-archive/mithril-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Mithril-128 | pass | 3.08× | pass |
| Mithril-256 | pass | 3.11× | pass |
| Mithril-512 | pass | 3.16× | pass |

## Components and Conclusions

- Mithril is a Ring-LWR KEM (RRLWR_N=128, u16 coefficients mod 2^13); ring multiplication uses Toom-4 with a 32×32 Karatsuba base case (`karatsuba32_simple_u16`, ~576 scalar multiplications), and hashing uses NGCC SM3.
- **Vectorized mul32** (`asm/poly32.S`): RVV e16 m2 `vmul.vx` (32 lanes) replaces the Karatsuba base case: one 32-wide multiply-add per i (out[i..i+31] += a[i]·b), 128 vector instructions vs ~576 scalar multiplications + over a thousand additions. Toom-4 folding/interpolation remains in C (gcc auto-vectorizes pointwise u16 loops).
- **Hardware SM3** (`asm/sm3.S → _shared/sm3/hw_compress.S`): auxfunc sm3_bit_compress delegates to K3 hardware SM3 (NGCC variant).
- Differential tests: complete KATs passed; mul32 is mathematically equivalent to the reference Karatsuba base case (u16 wrapping multiplication).
