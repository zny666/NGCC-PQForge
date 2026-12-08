# Native AArch64 Overlay

[中文](design.md)

Arithmetic is implemented in asm/permutation.S. Glue retains reference API and padding semantics.
Reproduce assembly with this candidate's tests/generate.py, not the shared historical generator.
The nonlinear layer factors common products and carries outputs through logical register renaming.
Theta batches independent rotations before state updates. The pqf_f1600 ABI is unchanged.
See tests/README.md for parent-only native differential, full KAT and qualification commands.
Independent native models, API/overlap/ABI differential and all frozen KAT families passed.
Serial 256-repetition 30x3 measurements show 1.789–1.819x end-to-end across four parameters.
