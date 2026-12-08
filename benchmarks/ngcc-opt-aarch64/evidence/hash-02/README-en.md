# AXIS: Advanced eXpandable Iterative Stream-based Hash (hash-02) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-02/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Two NEON registers execute the Boolean S-box in parallel. Assembly handles 32-beat extraction and 192-bit state updates, while SWAR/TBL transposes the constant stream.

Assembly entry points: [asm/tapes.S](../../../../vendor/ngcc-opt-aarch64/hash-02/asm/tapes.S), [asm/constants.S](../../../../vendor/ngcc-opt-aarch64/hash-02/asm/constants.S).

ISA requirements declared by the configuration: `AdvSIMD`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| AXIS-512 | [glue/AXIS-512.c](../../../../vendor/ngcc-opt-aarch64/hash-02/glue/AXIS-512.c) |
| AXIS-768 | [glue/AXIS-768.c](../../../../vendor/ngcc-opt-aarch64/hash-02/glue/AXIS-768.c) |
| AXIS-1024 | [glue/AXIS-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-02/glue/AXIS-1024.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
