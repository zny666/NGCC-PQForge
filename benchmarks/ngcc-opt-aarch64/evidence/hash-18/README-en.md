# Megascon Hash Function (hash-18) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MEGASCON-1024 | 5.50x | 90 |
| MEGASCON-384 | 8.32x | 90 |
| MEGASCON-384-XOF-1024 | 6.73x | 90 |
| MEGASCON-384-XOF-2048 | 5.15x | 90 |
| MEGASCON-384-XOF-256 | 6.52x | 90 |
| MEGASCON-512 | 4.99x | 90 |
| MEGASCON-512-XOF-1024 | 5.89x | 90 |
| MEGASCON-512-XOF-2048 | 5.08x | 90 |
| MEGASCON-512-XOF-256 | 5.71x | 90 |
| MEGASCON-768 | 6.75x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-18/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The 32 words of the 2048-bit permutation stay in SIMD registers. BCAX, EOR3, and XAR fuse nonlinear Boolean operations, three-way XORs, and rotations respectively; a separate entry point handles block absorption.

Assembly entry points: [asm/permute.S](../../../../vendor/ngcc-opt-aarch64/hash-18/asm/permute.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| MEGASCON-384<br>MEGASCON-512<br>MEGASCON-768<br>MEGASCON-1024<br>MEGASCON-384-XOF-256<br>MEGASCON-384-XOF-1024<br>MEGASCON-384-XOF-2048<br>MEGASCON-512-XOF-256<br>MEGASCON-512-XOF-1024<br>MEGASCON-512-XOF-2048 | [hash_asm.c](../../../../vendor/ngcc-opt-aarch64/hash-18/hash_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
