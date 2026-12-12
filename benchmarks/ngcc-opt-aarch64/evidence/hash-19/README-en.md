# MoFang Hash Function (hash-19) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MoFang-1024 | 4.36x | 90 |
| MoFang-256 | 5.05x | 90 |
| MoFang-256-XOF | 5.66x | 90 |
| MoFang-512 | 6.50x | 90 |
| MoFang-768 | 5.31x | 90 |
| MoFang-768-XOF | 3.18x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-19/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

MoFang keeps its state and two round schedules in NEON registers, pairing even and odd rounds. The two DBL paths share a third schedule to reduce repeated computation.

Assembly entry points: [asm/mofang.S](../../../../vendor/ngcc-opt-aarch64/hash-19/asm/mofang.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| MoFang-256 | [MoFang-256.c](../../../../vendor/ngcc-opt-aarch64/hash-19/MoFang-256.c) |
| MoFang-512 | [MoFang-512.c](../../../../vendor/ngcc-opt-aarch64/hash-19/MoFang-512.c) |
| MoFang-768 | [MoFang-768.c](../../../../vendor/ngcc-opt-aarch64/hash-19/MoFang-768.c) |
| MoFang-1024 | [MoFang-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-19/MoFang-1024.c) |
| MoFang-256-XOF | [MoFang-256-XOF.c](../../../../vendor/ngcc-opt-aarch64/hash-19/MoFang-256-XOF.c) |
| MoFang-768-XOF | [MoFang-768-XOF.c](../../../../vendor/ngcc-opt-aarch64/hash-19/MoFang-768-XOF.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
