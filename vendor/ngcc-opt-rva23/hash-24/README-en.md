# hash-24 QuantaSylva: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. A ChaCha-style ARX hash.

## Kernels (asm/gen_qsh.py → asm/qsh.S)
- `pqf_qsh_galong64/32`: parallel quarter rounds over 16 G_along tuples. axis0 uses contiguous blocks; axis1 uses stride-4. w=64 uses e64 m4 vror.vi; w=32 uses e64 loads + shift-based rotation + masking.
- `pqf_qsh_plane`: apply_plane word permutation via vrgather (split into two 32-word halves, e64 m8 VLMAX=32).
- Glue qsh_rvv.c retains E3/R3/F3/sponge, with permutation-index table pqf_qsh_idx[2][2][64].

## Validation
Bit-for-bit agreement in 3×150=450 differential tests; complete KAT + 30×3 measurements confirm 2.12×/2.63×/2.59× (768/1024 meet the target; 512 is below_target).
