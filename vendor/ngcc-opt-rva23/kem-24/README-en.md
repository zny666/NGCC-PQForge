# kem-24 MORNING-Scabbard: RVA23 Vectorized Toom-Cook Base Case + Hardware SM3 (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Scabbard is a Kyber-like KEM (SCABBARD_N=64/128/256), using Toom-Cook ring multiplication (9 N_SM_16×N_SM_16 u16 schoolbook products) and NGCC SM3 hashing. 3 parameter sets.

## Kernels
- `asm/poly16.S` `pqf_scabbard_mul16(acc,a,b,n)`: RVV e16 m4 (VLMAX 64) `vmul.vx` strip-mines NxN schoolbook multiply-accumulate, n=N_SM_16=16/32/64. Replaces the 9 inner schoolbook products in `poly_TC_pointwise_acc`.
- `asm/sm3.S`: hardware SM3 compression.

## Glue
`poly_rvv_<param>.c` (each parameter's poly.c replaces only pointwise_acc → 9×mul16), `auxfunc_rvv.c`/`drng_rvv.c` (hardware SM3). Other functions in poly.c differ between parameters, so dispatch is parameter-specific.

## K3 Notes
e16 m4 VLMAX=64 covers n≤64 in one chunk; the immediate limit ≤31 requires li+vsetvli.

## Validation
Complete KAT + 30×3 measurements confirm 3/3 target, 3.30×/5.02×/8.45×.
