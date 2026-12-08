# MAMBA-Frost (kem-20) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-20/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Frost matrix computation uses NEON low-halfword multiply-add, accumulating in Z/(2^16) while preserving truncation. AES parameter sets generate the corresponding data through hardware AES rounds.

Assembly entry points: [asm/aes.S](../../../../vendor/ngcc-opt-aarch64/kem-20/asm/aes.S), [asm/matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-20/asm/matrix.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_AES`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| MAMBA-Frost-128 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost128.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost128.c) |
| MAMBA-Frost-192 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost192.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost192.c) |
| MAMBA-Frost-256 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost256.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost256.c) |
| MAMBA-Frost-384 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost384.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost384.c) |
| MAMBA-Frost-512 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost512.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost512.c) |
| MAMBA-Frost-CC-128 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc128.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc128.c) |
| MAMBA-Frost-CC-192 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc192.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc192.c) |
| MAMBA-Frost-CC-256 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc256.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc256.c) |
| MAMBA-Frost-CC-384 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc384.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc384.c) |
| MAMBA-Frost-CC-512 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc512.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc512.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
