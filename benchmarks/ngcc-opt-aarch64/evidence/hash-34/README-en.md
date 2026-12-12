# WChain Hash Function (hash-34) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| WChain-V1-512 | 1.95x | 90 |
| WChain-V2-1024 | 1.26x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-34/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

WChain V1 implements the entire compression process in scalar assembly, continuously maintaining the working state and fusing the message recurrence. V2 places the two independent 64-bit halves in NEON lanes with shared round organization.

Assembly entry points: [asm/compression.S](../../../../vendor/ngcc-opt-aarch64/hash-34/asm/compression.S), [asm/compression-v2.S](../../../../vendor/ngcc-opt-aarch64/hash-34/asm/compression-v2.S).

ISA requirements declared by the configuration: .

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| WChain-V1-512 | [glue/wchain_c.c](../../../../vendor/ngcc-opt-aarch64/hash-34/glue/wchain_c.c) |
| WChain-V2-1024 | [glue/v2/wchain_c.c](../../../../vendor/ngcc-opt-aarch64/hash-34/glue/v2/wchain_c.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
