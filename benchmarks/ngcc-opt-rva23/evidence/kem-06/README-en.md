# BRA (kem-06) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: BRA-128 = 36.24×, BRA-256 = 46.86×, BRA-512 = 66.82×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-06/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 145 members, 0.88MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/bra-1/`, board k3-p213 `~/pqf-rva23-archive/bra-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| BRA-128 | pass | 36.24x | target |
| BRA-256 | pass | 46.86x | target |
| BRA-512 | pass | 66.82x | target |

## Second round: shared hardware SM3 (incremental gain)

This candidate's original hot spot (GF(2^m)/gf2x etc.) was fixed in round one, but its own software SM3 compression `sm3_bit_compress` was still on the auxiliary-hashing path. This round replaces it with the repository's verified **K3 hardware SM3 kernel** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh `vsm3c.vi`/`vsm3me.vv` draft encodings). Compatibility was checked item by item: same IV, same variant constants (`0x79cc4519`/`0x7a879d8a`), same big-endian loading, same `dgst[i] ^= A..H` chaining, same signature - so **only the compress body is replaced**, everything else verbatim.

**Increment** (this round's cumulative / round one's published):

| Parameter | Round 1 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| BRA-128 | 33.46x | 34.08x | 1.018x | pass |
| BRA-256 | 42.66x | 44.57x | 1.045x | pass |
| BRA-512 | 61.91x | 63.44x | 1.025x | pass |

Confirmation run `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain** - the cumulative figure includes round one.

## Third round: the second SM3 copy inside the DRNG (incremental gain)

Round two only replaced `auxfunc.c`. This candidate ships a **second, contract-identical `sm3_bit_compress` inside `drng.c`**, and its DRNG is called from the real API (not only the KAT generator), so round two understated SM3's share. This round wires that copy to the same shared hardware kernel; the compatibility checks are exactly those of round two (same IV, same variant constants, same big-endian loading, same chaining, same signature), everything else verbatim.

**Increment** (this round's cumulative / round two's published):

| Parameter | Round 2 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| BRA-128 | 34.08x | 36.24x | 1.064x | pass |
| BRA-256 | 44.57x | 46.86x | 1.051x | pass |
| BRA-512 | 63.44x | 66.82x | 1.053x | pass |
Confirmation run `--qualify --batches 3 --workers 1 --cpu 2`, alternating AB/BA, 30 samples per side, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain**.

## Components and Conclusions

- **GF(2^m) field multiplication**: reference bit-serial shift-XOR `rbc_elt_ur_mul`/`ur_sqr` → zvbc hardware carry-less multiplication `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, shared `_shared/gf2/clmul.S`). m=67/83/127 (2 limbs each).
- Sparse-modulus folding in reduce, the inversion schedule (M-2 steps, now using fast multiplication), nth_root, and the sampling/serialization ABI retain the reference verbatim.
- Differential tests: 3 fields × 500 runs × 5 operations (mul/ur_mul/sqr/inv/reduce), 7500 bit-for-bit matches.
