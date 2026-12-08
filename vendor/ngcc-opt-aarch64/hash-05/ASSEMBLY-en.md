# uHash AArch64 Assembly

[中文](ASSEMBLY.md)

Covers `uHash-512`, `uHash-768`, and `uHash-1024`.

`asm/cipher.S` implements the complete 52-round cipher in registers with two
nibble S-box `TBL` operations per byte vector, byte/nibble permutations, and
vector XOR/shift operations. It also implements the arbitrary F/G nibble
permutations used by the key schedule. Only caller-saved registers are used.

`hash_asm.c` builds round keys in a fixed stack buffer instead of allocating
53 individual buffers, and implements the existing branching hash workflow.
The original IVs, padding's partial-byte addition, counters, branch feedback,
and final-key deltas are preserved, including reference behavior for unsupported
digest lengths. No cryptographic algorithm fixes are claimed.

The parameter's original file is included to retain reference constants and
helpers; the assembly cipher is on the new `CryptHash` execution path.

Use the build command in `../hash-03/ASSEMBLY.md` with `--id hash-05`, then
run this directory's `test_assembly.py` with the same baseline, optimized module
root, and an external `--output` JSON path. The test entry point uses the suite
in the other owned directory `../hash-03`; neither uses global test writers.
See that document for full-KAT, paired measurement, and qualification rules.
