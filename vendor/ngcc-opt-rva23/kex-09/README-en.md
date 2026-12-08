# kex-09 TriQ-KEX: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Uses the same gf2x.c source as TriQ-KEM: the bit-serial schoolbook base case is replaced by zvbc clmul accumulation (`asm/gf2.S` → `_shared/gf2/clmul.S`), while Karatsuba recursion is retained.

## Validation
Bit-for-bit agreement in vect_mul differential tests across 4 parameter sets × 40 runs; complete KAT + 30×3 measurements confirm 3.82×/5.54×/4.67×/6.27× (target).
