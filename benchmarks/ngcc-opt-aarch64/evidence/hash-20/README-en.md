# Mozi Hash Function (hash-20) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MOZI-1024 | 4.46x | 90 |
| MOZI-384 | 4.62x | 90 |
| MOZI-384-XOF-1024 | 4.61x | 90 |
| MOZI-384-XOF-2048 | 4.72x | 90 |
| MOZI-384-XOF-256 | 5.90x | 90 |
| MOZI-512 | 4.40x | 90 |
| MOZI-512-XOF-1024 | 3.74x | 90 |
| MOZI-512-XOF-2048 | 3.40x | 90 |
| MOZI-512-XOF-256 | 4.14x | 90 |
| MOZI-768 | 4.22x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-20/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The AdvSIMD core uses a fixed state layout, implementing MDS rotations through compile-time register routing. EOR3 and vector Boolean operations combine the mixing steps.

Assembly entry points: [asm/mozi.S](../../../../vendor/ngcc-opt-aarch64/hash-20/asm/mozi.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| MOZI-384 | [MOZI-384.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-384.c) |
| MOZI-512 | [MOZI-512.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-512.c) |
| MOZI-768 | [MOZI-768.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-768.c) |
| MOZI-1024 | [MOZI-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-1024.c) |
| MOZI-384-XOF-256<br>MOZI-384-XOF-1024<br>MOZI-384-XOF-2048 | [MOZI-384-XOF.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-384-XOF.c) |
| MOZI-512-XOF-256<br>MOZI-512-XOF-1024<br>MOZI-512-XOF-2048 | [MOZI-512-XOF.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-512-XOF.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
