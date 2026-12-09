# TriQ-KEM (kem-37) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (4/4 parameter sets target: TriQ-KEM-128 = 4.12×, 256 = 5.84×, 384 = 6.20×, 512 = 6.38×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-37/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 162 members, 2.1MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/triq-1/`, board k3-p213 `~/pqf-rva23-archive/triq-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| TriQ-KEM-128 | pass | 5.21× | target |
| TriQ-KEM-256 | pass | 6.70× | target |
| TriQ-KEM-384 | pass | 6.79× | target |
| TriQ-KEM-512 | pass | 7.44× | target |

## Second round: shared hardware SM3 (incremental gain)

This candidate's original hot spot (GF(2^m)/gf2x etc.) was fixed in round one, but its own software SM3 compression `sm3_bit_compress` was still on the auxiliary-hashing path. This round replaces it with the repository's verified **K3 hardware SM3 kernel** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh `vsm3c.vi`/`vsm3me.vv` draft encodings). Compatibility was checked item by item: same IV, same variant constants (`0x79cc4519`/`0x7a879d8a`), same big-endian loading, same `dgst[i] ^= A..H` chaining, same signature - so **only the compress body is replaced**, everything else verbatim.

**Increment** (this round's cumulative / round one's published):

| Parameter | Round 1 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| TriQ-KEM-128 | 4.11x | 5.21x | 1.266x | pass |
| TriQ-KEM-256 | 5.82x | 6.70x | 1.151x | pass |
| TriQ-KEM-384 | 6.20x | 6.79x | 1.095x | pass |
| TriQ-KEM-512 | 6.51x | 7.44x | 1.143x | pass |

Confirmation run `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain** - the cumulative figure includes round one.

## Components and Conclusions

- **GF(2)[x] polynomial multiplication**: reference recursive Karatsuba (8-word threshold) + bit-serial schoolbook base case (64 bitwise shift-XORs per word). Only schoolbook is replaced with zvbc carry-less multiply-accumulate `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, shared `_shared/gf2/clmul.S`), reducing base-case work by 64×; Karatsuba recursion and modular reduction retain the reference verbatim.
- Speedups are lower than for gf2 field-multiplication candidates (BRA/kem-10) because the reference already uses Karatsuba to reduce the share of schoolbook work, but consistently meet the threshold.
- Differential tests: 4 parameter sets × 40 random full-word polynomial vect_mul runs, all bit-for-bit identical (VEC_N_SIZE_64 = 255/787/1526/2463).
