# Eijen AArch64 Overlay

[中文](design.md)

`asm/permutation.S` keeps two columns per vector. The four independent
MixQuad groups are interleaved instruction by instruction. The two sigma
shuffles and intervening linear layer are fused into three-input XORs:
each output word is the XOR of the other three words in its permuted
column. Commuting these XOR operands pairs each output lane with one
direct vector operand and one or two `ext #8` operands.

Two rounds alternate between register banks v0–v15 and v16–v31. This
avoids copying each complete intermediate state. The last output uses
an exhausted source register and one final vector move, keeping scratch
storage in registers without changing the reference word permutation.

Glue retains the reference API, capacity feed-forward, partial-bit padding,
streaming semantics, and output placement.

To regenerate this candidate alone, import `tests/generate.py` and call
`eijen()`. Its main entry point also regenerates other hash candidates.

`tests/kernel_round2.py` compares all five parameter modules with an
independent scalar model using arbitrary states and round constants,
unaligned state buffers, and guards. `tests/validate.py --id hash-09`
checks API differential cases, streaming, overlap, ABI preservation,
and all four frozen KAT families per parameter.
