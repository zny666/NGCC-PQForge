# kem-13 DKEM: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Ding/Kyber-style NTT (Montgomery fqmul + Barrett).

## Kernels (asm/gen_ntt.py → asm/ntt.S)
- Forward CT: t=fqmul(zeta,r[j+len]); r[j+len]=r[j]-t; r[j]=r[j]+t (int16 wraparound), with zeta ascending from index 1.
- Inverse GS NTT: r[j]=barrett(t+r[j+len]); r[j+len]=fqmul(zeta,r[j+len]-t), with zeta descending from LEN-1 (gs_small uses negative-stride vlse16); final multiplication by f.
- Montgomery: vmul/vmulh+QINV+unsigned-borrow mask (mu). Barrett: vwmul v=round(2^26/q), +2^25, >>26, narrow16, *q, sub.
- **DKEM-512 (q=7681) forward transform applies an extra full-array Barrett reduction after the len=64/8 stages** (int16 headroom is only ~4.3q), symbol `pqf_dke_ntt_512_7681_br`; DKEM-128/256 (N=256,q=3329) omit this step.
- Glue ntt_rvv.c includes reference ntt.c with renaming to obtain DKE_zetas and dispatches by DKE_N/DKE_Q; DKE_basemul/reduce retain the reference.

## Validation
Bit-for-bit agreement in 2 modes × 300 runs × 2 transform differential tests; see the evidence directory for complete KAT + 30×3 confirmation.

## Hardware SM3 (Main Benefit)
Software SM3 accounts for ~65% of DKEM end-to-end time (static sm3_bit_compress in auxfunc.c/drng.c, NGCC variant 0x7a879d8a).
`auxfunc_rvv.c`/`drng_rvv.c` delegate it to shared K3 hardware SM3 (`asm/sm3.S` → `_shared/sm3/hw_compress.S`, 5.6×).
NTT alone yields only ~1.05× (SM3 dominates); NTT + hardware SM3 together yield 2.19×/2.24×/3.07× (512 meets the target; 128/256 are below_target, with remaining time spread across poly/sampling/packing and other overhead).
