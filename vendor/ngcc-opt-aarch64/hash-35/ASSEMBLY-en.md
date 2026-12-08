# Wish Native AArch64 Overlay

[中文](ASSEMBLY.md)

`asm/aes.S` computes four independent keyless AES encryption rounds with
`AESE` using a zero key followed by `AESMC`. `wish_asm.c` retains the frozen
padding, constants, mixing indices, block-number tweak, capacity feedforward,
and digest extraction. Both Wish512 and Wish1024 are supported.

The assembly is a leaf routine using only caller-saved registers; the library
build requires native AArch64 and FEAT_AES. It does not require SVE or SM3.
`implementation.json` is consumed by `tools/arm_optimization.py`.

`generate.py` mechanically derives these three owned AES-hash overlays from
the frozen reference sources. It also generates Pavelor's fixed permutation
schedule and Garnet's register-resident rounds. Do not run it during a build
or measurement; rebuild receipts after any source change.

`test_assembly.py` accepts `--baseline`, `--optimized`, `--harness`, `--output`,
`--workers`, and optional `--id`. It records every input and both digests,
tests all bit lengths through 2048 plus rate/buffer boundaries and unaligned
inputs/outputs, and verifies input immutability and output canaries.
Without `--differential-only`, it runs all frozen KAT files, using `--full`
where the ledger contains long-message or million-iteration vectors.
Ledger hashes use the harness's canonical text format, not raw file hashes.

Evidence is outside the workspace:
`/Users/bytedance/Library/Caches/pqforge-arm-optimization/aes-hashes/`.
The latest paired run is `paired-new-runner/`, full correctness is
`full-validation-final/`, compiled modules and receipts are `final-build/`,
and the complete delivery archive is `delivery/`.

The corrected hash runner includes the actual digest in its public checksum.
Earlier `exploratory-v1` through `exploratory-v4` runs are historical tuning
data using the old checksum behavior, not final acceptance evidence.
The final paired run uses 56-byte messages, five alternating batches of
300 samples, one worker, and no CPU affinity. It is exploratory, not a
coordinated `--qualify` run. Wish exceeds the 3.5x target at both parameters.
