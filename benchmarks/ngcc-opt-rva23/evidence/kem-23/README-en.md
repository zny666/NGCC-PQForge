# Mito (kem-23) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (9/9 parameter sets target: 7.23–9.36×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-23/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks (clean rerun, no concurrent contention).
- **Archive**: 252 members, 5.5MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/mito-1/`, board k3-p213 `~/pqf-rva23-archive/mito-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Mito-1-128 | pass | 7.27x | target |
| Mito-1-256 | pass | 7.24x | target |
| Mito-1-512 | pass | 9.02x | target |
| Mito-1-E-128 | pass | 7.23x | target |
| Mito-1-E-256 | pass | 8.20x | target |
| Mito-1-E-512 | pass | 8.46x | target |
| Mito-2-E-128 | pass | 7.75x | target |
| Mito-2-E-256 | pass | 8.22x | target |
| Mito-2-E-512 | pass | 9.36x | target |

## Second round: shared hardware SM3 (incremental gain)

This candidate's original hot spot (GF(2^m)/gf2x etc.) was fixed in round one, but its own software SM3 compression `sm3_bit_compress` was still on the auxiliary-hashing path. This round replaces it with the repository's verified **K3 hardware SM3 kernel** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh `vsm3c.vi`/`vsm3me.vv` draft encodings). Compatibility was checked item by item: same IV, same variant constants (`0x79cc4519`/`0x7a879d8a`), same big-endian loading, same `dgst[i] ^= A..H` chaining, same signature - so **only the compress body is replaced**, everything else verbatim.

**Increment** (this round's cumulative / round one's published):

| Parameter | Round 1 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| Mito-1-128 | 4.83x | 5.10x | 1.055x | pass |
| Mito-1-256 | 5.74x | 6.03x | 1.051x | pass |
| Mito-1-512 | 8.06x | 8.20x | 1.018x | pass |
| Mito-1-E-128 | 4.74x | 4.99x | 1.052x | pass |
| Mito-1-E-256 | 6.39x | 6.67x | 1.044x | pass |
| Mito-1-E-512 | 7.49x | 7.63x | 1.018x | pass |
| Mito-2-E-128 | 5.29x | 5.63x | 1.064x | pass |
| Mito-2-E-256 | 6.66x | 6.94x | 1.042x | pass |
| Mito-2-E-512 | 8.42x | 8.68x | 1.032x | pass |

Confirmation run `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain** - the cumulative figure includes round one.

## Third round: the second SM3 copy inside the DRNG (incremental gain)

Round two only replaced `auxfunc.c`. This candidate ships a **second, contract-identical `sm3_bit_compress` inside `drng.c`**, and its DRNG is called from the real API (not only the KAT generator), so round two understated SM3's share. This round wires that copy to the same shared hardware kernel; the compatibility checks are exactly those of round two (same IV, same variant constants, same big-endian loading, same chaining, same signature), everything else verbatim.

**Increment** (this round's cumulative / round two's published):

| Parameter | Round 2 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
| Mito-1-128 | 5.10x | 7.27x | 1.425x | pass |
| Mito-1-256 | 6.03x | 7.24x | 1.200x | pass |
| Mito-1-512 | 8.20x | 9.02x | 1.101x | pass |
| Mito-1-E-128 | 4.99x | 7.23x | 1.448x | pass |
| Mito-1-E-256 | 6.67x | 8.20x | 1.230x | pass |
| Mito-1-E-512 | 7.63x | 8.46x | 1.109x | pass |
| Mito-2-E-128 | 5.63x | 7.75x | 1.376x | pass |
| Mito-2-E-256 | 6.94x | 8.22x | 1.184x | pass |
| Mito-2-E-512 | 8.68x | 9.36x | 1.078x | pass |
Confirmation run `--qualify --batches 3 --workers 1 --cpu 2`, alternating AB/BA, 30 samples per side, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain**.

## Components and Conclusions

- Mito is a code-based KEM using ring multiplication in GF(2)[x]/(x^n−1). The reference `gf2x.c` Karatsuba base case `schoolbook_mul` performs bit-by-bit shift/masked XOR (64 bits per word × n words), making it the ring-multiplication hotspot.
- **zvbc carry-less multiplication** (`asm/gf2.S → _shared/gf2/clmul.S`): `schoolbook_mul` becomes `pqf_clmul_acc(c+i+j, a[i], b[j])` (vclmul/vclmulh compute a 64×64→128 GF(2)[x] product and XOR-accumulate it in one operation), reducing inner-loop work by 64×; the Karatsuba threshold drops from 16 to 8 to reduce recursion. All 9 parameter sets share the same `gf2x.c` (bit-for-bit identical), covered by one glue layer.
- Larger PARAM_N (n≈10⁵ at level 512) increases the share of ring multiplication and yields larger gains (8.4×).
- Differential tests: 4 representative parameter sets (VN=161/241/1021/1661) × 60 random/sparse-input `vect_mul_1` runs, all bit-for-bit identical.
