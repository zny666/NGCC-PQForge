# kem-18 Loong: RVA23 Vectorized Schoolbook Ring Multiplication + Hardware SM3 (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Loong is a lattice KEM modulo Q=8191 (2^13−1), with N=12/16/20/24, negacyclic matrix ring multiplication + schoolbook poly_mul, and NGCC SM3 hashing. The 4 parameter sets share poly.c/auxfunc.c.

## Kernels
- `asm/poly.S` `pqf_loong_mulacc(t,a,b,n)`: RVV `vwmul.vx` (e16→e32 widening signed multiplication) strip-mines schoolbook accumulation t[i+j] += a[i]·b[j] (t is pre-zeroed). Folding + standard_mod (Mersenne reduction) remain in C.
- `asm/sm3.S → _shared/sm3/hw_compress.S`: hardware SM3 compression.

## Glue
`poly_rvv.c` (schoolbook poly_mul → mulacc), `auxfunc_rvv.c`/`drng_rvv.c` (hardware SM3).

## K3 Notes
Widening multiplication vwmul.vx produces e32 m2 results; vsetvli must switch e16↔e32 for accumulation; int16 operands use signed lh loads.

## Validation
Complete KAT + 30×3 measurements confirm 3/4 pass (256/384/512 2.60–2.93×; 128 2.40× below_target).

## Verification Update (Vectorized Mersenne Reduction)
pcprof profiling confirms that SM3 accounts for ~38% of Loong128 (already hardware-accelerated, correcting the inference of a "low SM3 share"), and matrix/schoolbook operations for ~46%. Adds `asm/fold.S` `pqf_loong_fold`: branch-based Mersenne reduction (mod 8191) in negacyclic folding becomes branchless e32 vector operations (vmax absolute value + masked conditional subtraction + vrsub sign correction + vnclip narrowing). Result: 4/4 pass (128 2.40×→2.61×).
