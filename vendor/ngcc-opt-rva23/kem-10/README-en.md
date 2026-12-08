# kem-10 C-Multi-UR-AG: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. The hotspot is GF(2^m) field multiplication (m=79/127/181), on which q-polynomial and matrix operations are based.

## Kernels
- `rbc_elt_rvv.c`: includes reference rbc_elt.c with renaming, replacing four product entry points with RVV zvbc carryless multiplication (`field_rvv.inc` + `asm/gf2.S` → `_shared/gf2/clmul.S`).
- Reduction/inversion scheduling/nth_root/ABI retain the reference verbatim. qpoly/rbc_mat automatically benefit from faster field multiplication.

## Validation
Bit-for-bit agreement in 3 fields × 500 × 5 operations = 7500 differential tests; complete KAT + 30×3 measurements confirm 38.6×/55.7×/21.1× (target).
