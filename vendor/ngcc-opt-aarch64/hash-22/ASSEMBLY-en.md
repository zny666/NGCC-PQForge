# Pavelor Native AArch64 Overlay

[中文](ASSEMBLY.md)

`asm/aes.S` implements the exact 24-round, 20-lane PAFF schedule. Each AES
encryption round is `AESE(zero)` then `AESMC` then XOR with the original
source key lane. All next lanes are written to a 320-byte aligned stack
buffer before replacing the current state. Lane 7 uses the frozen round
constant XOR lane 8, without an AES round.

`pavelor_asm.c` preserves the reference initialization, bit padding, extra
padding permutation at rate-minus-one bits, and multi-block squeezing.
The three supported digests are 512, 768, and 1024 bits.
The leaf routine uses only caller-saved registers and requires FEAT_AES.
It uses neither SVE nor SM3.

Build with `tools/arm_optimization.py` and this directory's
`implementation.json`. `test_assembly.py` invokes the owned AES-hash
validation driver; arguments and evidence locations are documented in
`../hash-35/ASSEMBLY.md`.

All three parameters exceed the 3.5x stretch target in the corrected-runner
exploratory 56-byte API measurements. Coordinated qualification is separate.
