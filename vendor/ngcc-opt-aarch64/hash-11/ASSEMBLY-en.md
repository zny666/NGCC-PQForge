# Garnet Native AArch64 Overlay

[中文](ASSEMBLY.md)

`asm/aes.S` provides an AES-only test entry, a complete permutation round,
and a fixed-round sequence entry. The sequence keeps all sixteen 128-bit
state lanes in caller-saved vector registers across rounds.

The exact round order is keyless AES encryption round followed by key XOR,
column mixing, Fibonacci constant addition, then diagonal mixing.
Column and diagonal mixing use the frozen GF(2^128) polynomials with
low-word reducers `0x87` and `0x20008005`, respectively. For each quadruple,
the output is `s[i] XOR total XOR 2*(s[i] XOR s[i+1])`. Signed lane masks,
an eight-byte rotation, and a `{reducer, 1}` mask implement full 128-bit
doubling, including the low-to-high carry. SHA3 `EOR3` combines three XORs.

The C overlays preserve all frozen absorption positions, IVs, capacities,
bit padding, message length injection, round counts, feedforward, and
squeezing. They intentionally preserve the repaired reference profile for
both Garnet_1024 labels. They do not claim to implement an alternative
author profile or repair additional algorithm behavior.

The constant-row stride is 48 bytes for Garnet_512.c and 24 bytes for the
other variants. All eight parameter modules use their original selected
512-capacity source plus the original 768/1024 dispatch structure.
Assembly requires FEAT_AES and FEAT_SHA3, never SVE or SM3.
No callee-saved vector or general-purpose registers are touched.

Build using `tools/arm_optimization.py` and `implementation.json`.
`test_assembly.py` invokes the owned AES-hash validation driver; see
`../hash-35/ASSEMBLY.md` for its arguments and stable cache evidence paths.
Every frozen KAT file passes. The two 1024 labels have only two frozen
files each; absent long-message/loop expectations are not claimed as tests.

All eight parameters exceed 2.5x in the corrected-runner exploratory
56-byte end-to-end API measurements. The 3.5x stretch target is not met.
Coordinated qualification remains separate from these exploratory results.
