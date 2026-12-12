# TaiChi (hash-25) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TaiChi-1024 | 4.22x | 90 |
| TaiChi-512 | 4.72x | 90 |
| TaiChi-768 | 4.25x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-25/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The permutation is unrolled into a fixed assembly schedule, using vector XOR, AND, shifts, and addition for round computation while preserving the algorithm constants and state layout.

Assembly entry points: [asm/permutation.S](../../../../vendor/ngcc-opt-aarch64/hash-25/asm/permutation.S).

ISA requirements declared by the configuration: `AdvSIMD`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| TaiChi-512 | [glue/TaiChi-512.c](../../../../vendor/ngcc-opt-aarch64/hash-25/glue/TaiChi-512.c) |
| TaiChi-768 | [glue/TaiChi-768.c](../../../../vendor/ngcc-opt-aarch64/hash-25/glue/TaiChi-768.c) |
| TaiChi-1024 | [glue/TaiChi-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-25/glue/TaiChi-1024.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
