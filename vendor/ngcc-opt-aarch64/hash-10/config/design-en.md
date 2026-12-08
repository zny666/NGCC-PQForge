# Native AArch64 Overlay

[中文](design.md)

Arithmetic is implemented in asm/permutation.S. Glue retains reference API and padding semantics.
Reproduce generated sources with hash-09/tests/generate.py. No shared sources are modified.
