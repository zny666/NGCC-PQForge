# Laurus (hash-14) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Laurus-1024 | 3.01x | 90 |
| Laurus-512 | 2.76x | 90 |
| Laurus-768 | 2.97x | 90 |
| Laurus-XOF | 2.53x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-14/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The 1600-bit permutation is unrolled into a fixed assembly instruction sequence. EOR3 combines three-way XORs, XAR fuses XOR and rotation, and vector Boolean operations implement the nonlinear layer.

Assembly entry points: [asm/permutation.S](../../../../vendor/ngcc-opt-aarch64/hash-14/asm/permutation.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Laurus-512 | [glue/Laurus-512/laurus_512.c](../../../../vendor/ngcc-opt-aarch64/hash-14/glue/Laurus-512/laurus_512.c) |
| Laurus-768 | [glue/Laurus-768/laurus_768.c](../../../../vendor/ngcc-opt-aarch64/hash-14/glue/Laurus-768/laurus_768.c) |
| Laurus-1024 | [glue/Laurus-1024/laurus_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-14/glue/Laurus-1024/laurus_1024.c) |
| Laurus-XOF | [glue/Laurus-XOF/laurus_xof.c](../../../../vendor/ngcc-opt-aarch64/hash-14/glue/Laurus-XOF/laurus_xof.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
