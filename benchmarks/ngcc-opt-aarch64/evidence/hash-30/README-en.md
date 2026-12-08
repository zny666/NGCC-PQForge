# ZC-DM (hash-30) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-30/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The 1280-bit ZuD round function keeps its state in scalar registers. The generic 1536-bit path uses 24-lane NEON with BCAX/EOR3/XAR; fixed 6/12-round entry points unroll the scalar schedule and rho register renaming.

Assembly entry points: [asm/permute.S](../../../../vendor/ngcc-opt-aarch64/hash-30/asm/permute.S), [asm/rounds1536.S](../../../../vendor/ngcc-opt-aarch64/hash-30/asm/rounds1536.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| ZC-DM-1280-512<br>ZC-DM-1280-768<br>ZC-DM-1280-1024 | [glue/ZuD-1280/plain/ZuD1280-plain.c](../../../../vendor/ngcc-opt-aarch64/hash-30/glue/ZuD-1280/plain/ZuD1280-plain.c) |
| ZC-DM-1536-512<br>ZC-DM-1536-768<br>ZC-DM-1536-1024 | [glue/1536/plain/ZuD1536-plain.c](../../../../vendor/ngcc-opt-aarch64/hash-30/glue/1536/plain/ZuD1536-plain.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
