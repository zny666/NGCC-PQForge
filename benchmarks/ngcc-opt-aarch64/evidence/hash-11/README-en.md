# Garnet (hash-11) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Garnet_1024 | 2.86x | 90 |
| Garnet_1024_DM4x4 | 2.71x | 90 |
| Garnet_512_Cap1024 | 2.69x | 90 |
| Garnet_512_Cap512 | 2.63x | 90 |
| Garnet_512_Cap640 | 2.30x | 90 |
| Garnet_512_Cap768 | 2.87x | 90 |
| Garnet_512_Cap896 | 2.76x | 90 |
| Garnet_768 | 2.63x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-11/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

AESE/AESMC accelerates the native AES rounds: the round transformation uses a zero round key before XOR with the algorithm's round key. Mixing of the wide state retains the original round structure.

Assembly entry points: [asm/aes.S](../../../../vendor/ngcc-opt-aarch64/hash-11/asm/aes.S).

ISA requirements declared by the configuration: `FEAT_AES`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Garnet_512_Cap512 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_512.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_512.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap640 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_640.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_640.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap768 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_768.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap896 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_896.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_896.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap1024<br>Garnet_768<br>Garnet_1024<br>Garnet_1024_DM4x4 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
