# Thunder (hash-33) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Thunder-1024 | 1.89x | 90 |
| Thunder-512 | 1.82x | 90 |
| Thunder-768 | 2.85x | 90 |
| Thunder-XOF-256 | 10.07x | 90 |
| Thunder-XOF-384 | 7.66x | 90 |
| Thunder-XOF-512 | 8.87x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-33/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Lane addresses and rotation amounts in the PHO step are fixed in scalar AArch64 assembly, with paired state loads and stores. The bridge code preserves the original absorption, padding, and output flow.

Assembly entry points: [asm/pho.S](../../../../vendor/ngcc-opt-aarch64/hash-33/asm/pho.S).

ISA requirements declared by the configuration: .

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Thunder-512 | [glue/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/CryptHash_AlgorithmInstance.c) |
| Thunder-768 | [glue/thunder768/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/thunder768/CryptHash_AlgorithmInstance.c) |
| Thunder-1024 | [glue/thunder1024/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/thunder1024/CryptHash_AlgorithmInstance.c) |
| Thunder-XOF-256 | [glue/Thunder-XOF-256/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/Thunder-XOF-256/CryptHash_AlgorithmInstance.c) |
| Thunder-XOF-384 | [glue/Thunder-XOF-384/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/Thunder-XOF-384/CryptHash_AlgorithmInstance.c) |
| Thunder-XOF-512 | [glue/Thunder-XOF-512/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/Thunder-XOF-512/CryptHash_AlgorithmInstance.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
