# HARE (kem-16) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (4/4 parameter sets meet the threshold: HARE-128-kr = 3.46× pass, 256-kr = 3.66×, 384-kr = 5.32×, 512-kr = 4.97× target; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-16/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 162 members, 2.2MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/hare-1/`, board k3-p213 `~/pqf-rva23-archive/hare-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| HARE-128-kr | pass | 3.72× | pass |
| HARE-256-kr | pass | 3.79× | target |
| HARE-384-kr | pass | 5.57× | target |
| HARE-512-kr | pass | 5.22× | target |

## Second round: shared hardware SM3 (incremental gain)

This candidate's original hot spot (GF(2^m)/gf2x etc.) was fixed in round one, but its own software SM3 compression `sm3_bit_compress` was still on the auxiliary-hashing path. This round replaces it with the repository's verified **K3 hardware SM3 kernel** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh `vsm3c.vi`/`vsm3me.vv` draft encodings). Compatibility was checked item by item: same IV, same variant constants (`0x79cc4519`/`0x7a879d8a`), same big-endian loading, same `dgst[i] ^= A..H` chaining, same signature - so **only the compress body is replaced**, everything else verbatim.

**Increment** (this round's cumulative / round one's published):

| Parameter | Round 1 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| HARE-128-kr | 3.46x | 3.72x | 1.074x | pass |
| HARE-256-kr | 3.69x | 3.79x | 1.027x | pass |
| HARE-384-kr | 5.32x | 5.57x | 1.048x | pass |
| HARE-512-kr | 4.96x | 5.22x | 1.052x | pass |

Confirmation run `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain** - the cumulative figure includes round one.

## Components and Conclusions

- **GF(2)[x] polynomial multiplication**: shared hare_core/ref/gf2x.c, bit-serial schoolbook base case (16-word threshold) → zvbc carry-less multiply-accumulate `pqf_clmul_acc` (shared `_shared/gf2/clmul.S`); Karatsuba recursion and modular reduction retain the reference verbatim.
- Differential tests: 4 parameter sets × 40 random full-word polynomial vect_mul runs, all bit-for-bit identical (VEC_N_SIZE_64 = 327/819/1639/2719).
