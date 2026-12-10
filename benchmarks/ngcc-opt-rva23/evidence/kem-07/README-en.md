# BRQC (kem-07) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: BRQC-128 = 86.89×, BRQC-256 = 25.89×, BRQC-512 = 59.99×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-07/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks; no other compute load on the board.
- **Archive**: complete evidence bundle, 145 members, 1.1MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/brqc-1/`, board k3-p212 `~/pqf-rva23-archive/brqc-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| BRQC-128 | pass | 86.89x | target |
| BRQC-256 | pass | 25.89x | target |
| BRQC-512 | pass | 59.99x | target |

## Second round: shared hardware SM3 (incremental gain)

This candidate's original hot spot (GF(2^m)/gf2x etc.) was fixed in round one, but its own software SM3 compression `sm3_bit_compress` was still on the auxiliary-hashing path. This round replaces it with the repository's verified **K3 hardware SM3 kernel** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh `vsm3c.vi`/`vsm3me.vv` draft encodings). Compatibility was checked item by item: same IV, same variant constants (`0x79cc4519`/`0x7a879d8a`), same big-endian loading, same `dgst[i] ^= A..H` chaining, same signature - so **only the compress body is replaced**, everything else verbatim.

**Increment** (this round's cumulative / round one's published):

| Parameter | Round 1 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| BRQC-128 | 74.12x | 78.59x | 1.060x | pass |
| BRQC-256 | 23.90x | 24.74x | 1.035x | pass |
| BRQC-512 | 56.36x | 57.69x | 1.023x | pass |

Confirmation run `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain** - the cumulative figure includes round one.

## Third round: the second SM3 copy inside the DRNG (incremental gain)

Round two only replaced `auxfunc.c`. This candidate ships a **second, contract-identical `sm3_bit_compress` inside `drng.c`**, and its DRNG is called from the real API (not only the KAT generator), so round two understated SM3's share. This round wires that copy to the same shared hardware kernel; the compatibility checks are exactly those of round two (same IV, same variant constants, same big-endian loading, same chaining, same signature), everything else verbatim.

**Increment** (this round's cumulative / round two's published):

| Parameter | Round 2 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| BRQC-128 | 78.59x | 86.89x | 1.106x | pass |
| BRQC-256 | 24.74x | 25.89x | 1.047x | pass |
| BRQC-512 | 57.69x | 59.99x | 1.040x | pass |
Confirmation run `--qualify --batches 3 --workers 1 --cpu 2`, alternating AB/BA, 30 samples per side, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain**.

## Components and Conclusions

- **GF(2^m) field multiplication**: reference `rbc_elt_ur_mul` bit-serial shift-XOR (precomputing 64 shifted copies, O(M·SIZE)) → zvbc hardware carry-less multiplication `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, 64×64→128); `pqf_mul_raw` uses SIZE² clmul operations and `pqf_sqr_raw` uses SIZE (cross terms cancel in characteristic 2). m=127/163/229, SIZE=2/3/4.
- **Inversion**: reference naive (M-2)-step square-and-multiply chain → Itoh-Tsujii addition chain (O(log M) multiplications).
- Sparse-modulus folding (pqf_reduce) and all serialization/sampling/comparison ABIs preserve reference semantics verbatim; one generic glue layer selects the field size from the parameter-specific rbc_elt.h.
- Differential verification: 3 fields × 500 runs × 5 operations (mul/ur_mul/sqr/inv/reduce), 7500 bit-for-bit matches.
- Exceeds the same AArch64 candidate (36×): zvbc hardware clmul + Itoh-Tsujii.
