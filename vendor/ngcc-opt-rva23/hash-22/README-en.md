# hash-22 Pavelor: RVA23 Hardware AES Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. The core of the Pavelor hash is the paff permutation: 20 state blocks × 24 rounds, each round containing 19 single AES rounds (`aesenc`) + round-constant injection into block 7.

## Kernel (asm/pavelor.S)
`pqf_pavelor_aesenc(msg, key, out)`: `vsetivli 4,e32,mf2` loads 16 bytes each from msg/key; `vaesem.vs` (zvkned) performs the SubBytes→ShiftRows→MixColumns→AddRoundKey middle round in a single instruction, then stores to out. Glue `pavelor_rvv.c` retains the reference paff structure and replaces only the `aesenc` body, previously using a bytewise S-box + GF multiplication, with this assembly call.

## Fallback
Hosts without zvkned hardware can use the `_shared/aes/aes_word.c` word-table AES fallback (see `_shared/fallbacks.json`).

## K3 Notes
Ratified zvkned encodings (vaesz/vaesem/vaesef) are executable on K3 as measured; e32 mf2 handles a single 16-byte block.

## Validation
Bit-for-bit agreement in differential tests for 3 parameter sets; complete KAT + 30×3 measurements confirm 9.52×/9.45×/11.85× (target).
