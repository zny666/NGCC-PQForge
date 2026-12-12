# MasterCube (hash-17) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MasterCube-1024 | 4.88x | 90 |
| MasterCube-512 | 7.50x | 90 |
| MasterCube-768 | 5.72x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-17/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The full 1536-bit state is arranged in vector registers. CrossMixs alternates computation between two register sets, with the fused SHA3 Boolean path selected at compile time.

Assembly entry points: [asm/mastercube.S](../../../../vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| MasterCube-512 | [MasterCube-512.c](../../../../vendor/ngcc-opt-aarch64/hash-17/MasterCube-512.c) |
| MasterCube-768 | [MasterCube-768.c](../../../../vendor/ngcc-opt-aarch64/hash-17/MasterCube-768.c) |
| MasterCube-1024 | [MasterCube-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-17/MasterCube-1024.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
