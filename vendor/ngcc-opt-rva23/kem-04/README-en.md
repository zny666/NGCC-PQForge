# kem-04 BAG-Piglet: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Bit-serial GF(2^m) field multiplication / byte-table squaring → zvbc clmul accumulation (`asm/gf2.S` → `_shared/gf2/clmul.S`). m=47/79/103/131. Reduction/inversion/ABI retain the reference implementation.

## Validation
Bit-for-bit agreement in 4 fields × 500 × 3 operations = 6000 differential tests; complete KAT + 30×3 measurements confirm 2.08×/2.86×/2.55×/2.51× (3/4 meet the target; 128 is below_target).

## Verification Update (Hardware SM3)
pcprof profiling confirms that software sm3_bit_compress accounts for 35.5% of bag_piglet_128 and rbc_elt_reduce for 33.3% (correcting the vague attribution to "other operations dominating"). Adds hardware SM3 through `asm/sm3.S` + `auxfunc_rvv.c`. Result: 4/4 meet the target (128 2.08×→2.81× pass). Remaining opportunity: iterative gf2 folding in rbc_elt_reduce is not vectorized.
