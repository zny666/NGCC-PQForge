# kex-01 ADKEX: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Shares Ding NTT + NGCC SM3 sources with DKEM.

## Kernels
- `ntt_rvv.c` + `asm/ntt.S`: Ding NTT (Montgomery + Barrett). ADKEX-512 forward transform has **no** intermediate Barrett reduction (unlike DKEM-512), using `pqf_dke_ntt_512_7681` (DKEM uses `_br`).
- `auxfunc_rvv.c`/`drng_rvv.c` + `asm/sm3.S`: software SM3 → shared K3 hardware SM3 (main benefit).

## Validation
Bit-for-bit agreement in NTT differential tests across 2 modes × 300 × 2 transforms; see the evidence directory for complete KAT + 30×3 confirmation.
