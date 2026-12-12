# LLH (hash-16) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| LLH-1024 | 1.75x | 90 |
| LLH-256 | 2.19x | 90 |
| LLH-512 | 2.07x | 90 |
| LLH-768 | 1.58x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-16/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The LLH core state stays in scalar registers throughout the round function, using rotation, XOR, and Boolean instructions directly. TBL rearranges bytes, and callee-saved registers are preserved according to the ABI.

Assembly entry points: [asm/llh.S](../../../../vendor/ngcc-opt-aarch64/hash-16/asm/llh.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| LLH-256 | [LLH-256/hash.c](../../../../vendor/ngcc-opt-aarch64/hash-16/LLH-256/hash.c) |
| LLH-512 | [LLH-512/hash.c](../../../../vendor/ngcc-opt-aarch64/hash-16/LLH-512/hash.c) |
| LLH-768 | [LLH-768/hash.c](../../../../vendor/ngcc-opt-aarch64/hash-16/LLH-768/hash.c) |
| LLH-1024 | [LLH-1024/hash.c](../../../../vendor/ngcc-opt-aarch64/hash-16/LLH-1024/hash.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
