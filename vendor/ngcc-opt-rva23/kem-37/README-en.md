# kem-37 TriQ-KEM: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. The TriQ hotspot is GF(2)[x] polynomial multiplication (mod X^n-1); the reference uses recursive Karatsuba + a bit-serial schoolbook base case.

## Kernels
- `gf2x_rvv.c`: retains reference gf2x.c verbatim (Karatsuba recursion, modular reduction, vect_mul ABI), replacing only bit-serial `schoolbook_mul` (64 shift-XOR operations per word) with zvbc carryless multiply-accumulate `pqf_clmul_acc` (`vclmul.vv`/`vclmulh.vv`, shared `_shared/gf2/clmul.S`). Base-case operation count drops by 64×.
- `asm/gf2.S` → `_shared/gf2/clmul.S`.

## Validation
Bit-for-bit agreement in vect_mul differential tests across 4 parameter sets × 40 random full-word polynomials; see the evidence directory for complete KAT + 30×3 confirmation.
