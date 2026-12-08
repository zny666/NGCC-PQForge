# kem-07 BRQC: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. BRQC is a rank-metric code-based KEM whose hotspot is GF(2^m) field arithmetic (m=127/163/229).

## Kernels

| File | Description |
|---|---|
| `rbc_elt_rvv.c` + `gf2_elt_rvv.inc` + `gf2_core_rvv.inc` + `asm/gf2.S` | Reference `rbc_elt_ur_mul` bit-serial shift-XOR (O(M·SIZE)) + naive (M-2)-step inversion → zvbc hardware carryless multiplication `pqf_clmul_acc` (vclmul.vv/vclmulh.vv, 64×64→128) + Itoh-Tsujii inversion chain. `pqf_mul_raw`/`pqf_sqr_raw` use SIZE²/SIZE clmul operations; sparse-modulus folding and all serialization/sampling ABIs match the reference verbatim. |

Field size is selected by parameter-specific rbc_elt.h (RBC_127/163/229); one generic glue implementation supports all three parameter sets.

## Validation

- Field-arithmetic differential tests: 3 fields × 500 runs × 5 operations (mul/ur_mul/sqr/inv/reduce), totaling 7500 bit-for-bit matches.
- See the evidence directory for complete KAT + 30×3 paired confirmation.
