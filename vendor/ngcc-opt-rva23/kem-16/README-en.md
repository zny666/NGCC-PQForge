# kem-16 HARE: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Shared hare_core/ref/gf2x.c: bit-serial schoolbook base case (threshold 16) → zvbc clmul accumulation (`asm/gf2.S` → `_shared/gf2/clmul.S`), retaining Karatsuba recursion.

## Validation
Bit-for-bit agreement in vect_mul differential tests across 4 parameter sets × 40 runs; complete KAT + 30×3 measurements confirm 3.46×/3.66×/5.32×/4.97× (target met).
