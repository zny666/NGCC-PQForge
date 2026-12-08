# kem-06 BRA: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. BRA is a rank-metric code-based KEM whose hotspot is GF(2^m) field multiplication (m=67/83/127).

## Kernels
- `rbc_elt_rvv.c`: includes reference rbc_elt.c with renaming (retaining reduction/inversion scheduling/sampling/serialization), replacing four product entry points (mul/sqr/ur_mul/ur_sqr) with RVV zvbc carryless multiplication.
- `field_rvv.inc`: ur_mul/ur_sqr use `pqf_clmul_acc` (schoolbook SIZE²/SIZE clmul operations) + reference reduction; inv/nth_root retain reference scheduling.
- `asm/gf2.S` → `_shared/gf2/clmul.S`: `vclmul.vv`/`vclmulh.vv` (64×64→128).

## Validation
Bit-for-bit agreement in 3 fields × 500 × 5 operations = 7500 differential tests; complete KAT + 30×3 measurements confirm 33.4×/42.8×/62.0× (target).
