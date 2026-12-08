# hash-03 C Hash: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. A nibble SPN hash (BigU-1536, 384-nibble state, 28 rounds).

## Kernel (asm/gen_chash.py → asm/chash.S)
`pqf_chash_round(s[384], r)` vectorizes the entire round (e8): two SBOX operations (16-entry vrgather, 3×128 blocks with m4); 9 row-mixing vxor operations (m2) + constants for 6 rows and columns; L/R operations over 6 rows × 4 subrounds (T1=L^R rotl P1 vrgather, L^=T1, R=rotr1(R^T1), m1); scalar round-constant injection. The glue retains state_from/to_bytes and the sponge.

## K3 Notes
m4 register-group bases must be aligned to 4 (the SBOX table uses v4); vsetivli immediates must be ≤31.

## Validation
Bit-for-bit agreement in 2×150=300 differential tests; complete KAT + 30×3 measurements confirm 5.47×/5.49× (target).
