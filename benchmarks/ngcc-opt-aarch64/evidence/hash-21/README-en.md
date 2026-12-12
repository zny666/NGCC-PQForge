# Neulaser (hash-21) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Neulaser-1024 | 2.28x | 90 |
| Neulaser-512 | 2.20x | 90 |
| Neulaser-768 | 2.35x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-21/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The nonlinear F function with 32-bit wraparound and reduction modulo 2^32−5 are implemented in leaf assembly. Vector table lookups, shifts, and additions perform the local core operations.

Assembly entry points: [asm/core.S](../../../../vendor/ngcc-opt-aarch64/hash-21/asm/core.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Neulaser-512<br>Neulaser-768<br>Neulaser-1024 | [hash_asm.c](../../../../vendor/ngcc-opt-aarch64/hash-21/hash_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
