# Dragon Hash Family (hash-07) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Dragon-1024 | 4.52x | 90 |
| Dragon-512 | 3.19x | 90 |
| Dragon-768 | 2.31x | 90 |
| Dragon-XOF-256 | 16.20x | 90 |
| Dragon-XOF-384 | 14.55x | 90 |
| Dragon-XOF-512 | 14.15x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-07/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

All 16 ARX rounds are unrolled into leaf assembly, keeping the state in registers throughout multiblock absorption and squeezing. The C bridge directly handles tail padding and XOF output of arbitrary bit length.

Assembly entry points: [asm/permutation.S](../../../../vendor/ngcc-opt-aarch64/hash-07/asm/permutation.S).

ISA requirements declared by the configuration: `AdvSIMD`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Dragon-512 | [glue/Dragon-512.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-512.c) |
| Dragon-768 | [glue/Dragon-768.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-768.c) |
| Dragon-1024 | [glue/Dragon-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-1024.c) |
| Dragon-XOF-256 | [glue/Dragon-XOF-256.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-XOF-256.c) |
| Dragon-XOF-384 | [glue/Dragon-XOF-384.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-XOF-384.c) |
| Dragon-XOF-512 | [glue/Dragon-XOF-512.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-XOF-512.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
