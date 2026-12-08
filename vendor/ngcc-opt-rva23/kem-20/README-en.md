# kem-20 MAMBA-Frost: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. One MAMBA-Frost hotspot is AES-128/256 ECB encryption (block encryption after key expansion).

## Kernels
- `aes_rvv.c`: includes reference aes_c.c with renaming (retaining key-expansion schedule layout and free), replacing two ECB encryption entry points with RVV zvkned.
- `asm/aes_ecb.S`: `pqf_aes128_ecb`/`pqf_aes256_ecb`, 8 blocks/iteration (e32 m4), `vaesz.vs` (initial round-key addition) + (Nr-1)×`vaesem.vs` (middle rounds) + `vaesef.vs` (final round without MixColumns). AES-128 Nr=10 (176B schedule), AES-256 Nr=14 (240B schedule). Round keys load with e32 mf2 vl=4 and broadcast through .vs.

## Validation
AES differential tests: 200 randomized key/plaintext cases (including odd/large block counts ≤200), with bit-for-bit agreement in AES-128+256 schedules and ECB.
See the evidence directory for complete KAT + 30×3 confirmation.

## Future Work
Matrix arithmetic (uint16 dot products/SHAKE row generation/gemm in frost_macrify) is another hotspot, with NEON optimization on ARM. This round first implements AES (9/10 parameter sets meet the target); matrix/SHAKE work is deferred.

## Verification Update (Vectorized Matrix Multiply-Add)
pcprof profiling confirms that `frost_mul_add_sa_plus_e` accounts for 94.6% of Frost-384 (AES only 1.15%, SHAKE negligible, correcting the previous attribution). 128/192/256/384 use the MATERIALIZED path; their strided `A[j*N+i]` dot products are reordered to k/j/i (contiguous A rows/out rows), with inner-loop `asm/macrify.S` `pqf_frost_muladd_row` (e16 m8 vmul.vx). `frost_macrify_rvv.c` is integrated by replacing the includers (frostNNN.c/frostccNNN.c). Result: 10/10 target, 16.7–27.1× (previously 9/10, with 384 only 2.43×).
