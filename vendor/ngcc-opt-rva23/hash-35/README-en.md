# hash-35 Wish: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Wish is an AES-based hash: state = num_lanes × 16 bytes.
Each step applies two AESR rounds (SubBytes+ShiftRows+MixColumns) to every lane + rcon/tweak XOR + a byte-mixing layer.

## Kernels (asm/wish.S)

| Kernel | Description |
|---|---|
| `pqf_wish_aesr(state, num_lanes)` | AESR == zvkned `vaesem.vs` (zero round key). lane[col*4+row] is AES column-major order; each 128-bit element group = one AES state. A single e32 m8 instruction processes all lanes (8/16) in parallel. |
| `pqf_wish_mix(state, mix8, nbytes)` | Byte permutation temp[b]=state[mix[b]] → `vrgather.vv` (e8, uint8 indices, vd≠vs2). |

Glue `wish_rvv.c` retains reference wish.c verbatim, replacing only the two per-lane AESR loops with bulk `pqf_wish_aesr`, and the byte loop in the mixing layer with `pqf_wish_mix` (the uint8 index table is generated from the reference int table).

## Validation and Measurements

- Differential tests: bit-for-bit agreement in 600 runs across 2 configurations × 300 random messages (including non-byte-aligned bit lengths).
- Confirmation: Wish512 87.3×, Wish1024 164.9× (target, complete KAT, 30×3 paired measurements).
- See [evidence](../../../benchmarks/ngcc-opt-rva23/evidence/hash-35).
