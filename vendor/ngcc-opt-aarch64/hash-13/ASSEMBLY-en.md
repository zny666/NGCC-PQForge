# Juzi AArch64 Assembly

[中文](ASSEMBLY.md)

Covers `JuziHash-512` and `JuziHash-1024`.

`asm/permute.S` implements the full 24-round, 2048-bit permutation with the
state in 16 caller-saved vector registers. The byte S-box uses three register
`TBL` nibble-Feistel stages. MDS uses the identity
`y_i = x_i ^ total ^ xtime(x_i ^ x_next)` with vector GF(256) reduction.
The three byte-permutation modes use `TBL`, `EXT`, and register moves.
Round constants are supplied in big-endian byte order.

`hash_asm.c` reuses the original bit padding and length serialization. It
preserves IV injection, sponge injection for 512, capacity feedback for 1024,
and the different output branches. The original API's errors are preserved.
Only candidate-local glue and real assembly are added.

Use the build command in `../hash-03/ASSEMBLY.md` with `--id hash-13`, then
run this directory's `test_assembly.py` with the same baseline, optimized module
root, and an external `--output` JSON path. The test entry point uses the suite
in the other owned directory `../hash-03`; neither uses global test writers.
See that document for full-KAT, paired measurement, and qualification rules.
