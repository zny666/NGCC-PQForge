# kem-22 Mithril: RVA23 Vectorized Toom-4 Base Case + Hardware SM3 (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Mithril is a Ring-LWR KEM (N=128, u16 mod 2^13), using Toom-4 ring multiplication and NGCC SM3 hashing. 3 parameter sets.

## Kernels
- `asm/poly32.S` `pqf_mithril_mul32(a,b,out[64])`: RVV e16 m2 `vmul.vx` 32×32→64 schoolbook multiplication (out pre-zeroed), replacing the reference `karatsuba32_simple_u16` base case (~576 scalar multiplications).
- `asm/sm3.S → _shared/sm3/hw_compress.S`: hardware SM3 compression.

## Glue
`poly_rvv.c` (arith/poly.c: karatsuba32 base case → mul32), `auxfunc_rvv.c` (sm3_bit_compress → hardware). Toom-4 folding/interpolation remain in C.

## Validation
Complete KAT + 30×3 measurements confirm 3/3 pass, 3.08–3.16×.
