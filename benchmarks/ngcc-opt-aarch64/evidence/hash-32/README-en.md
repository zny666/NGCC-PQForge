# ZC-EDMC (hash-32) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ZC-EDMC-1280-1024 | 1.80x | 90 |
| ZC-EDMC-1280-512 | 3.09x | 90 |
| ZC-EDMC-1280-768 | 1.77x | 90 |
| ZC-EDMC-1536-1024 | 3.57x | 90 |
| ZC-EDMC-1536-512 | 3.48x | 90 |
| ZC-EDMC-1536-768 | 2.49x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-32/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The 1280-bit ZuD permutation keeps its state in scalar registers. The 1536-bit implementation provides generic NEON rounds and fixed 6/12-round paths, using fused BCAX/EOR3/XAR operations and rho column renaming.

Assembly entry points: [asm/rounds.S](../../../../vendor/ngcc-opt-aarch64/hash-32/asm/rounds.S), [asm/rounds1536.S](../../../../vendor/ngcc-opt-aarch64/hash-32/asm/rounds1536.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| ZC-EDMC-1280-512<br>ZC-EDMC-1280-768<br>ZC-EDMC-1280-1024 | [glue/plain/ZuD1280-plain.c](../../../../vendor/ngcc-opt-aarch64/hash-32/glue/plain/ZuD1280-plain.c) |
| ZC-EDMC-1536-512<br>ZC-EDMC-1536-768<br>ZC-EDMC-1536-1024 | [glue/1536/plain/ZuD1536-plain.c](../../../../vendor/ngcc-opt-aarch64/hash-32/glue/1536/plain/ZuD1536-plain.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
