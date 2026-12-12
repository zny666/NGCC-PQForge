# Vedak (hash-27) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Vedak-1024 | 2.47x | 90 |
| Vedak-512 | 2.83x | 90 |
| Vedak-768 | 3.08x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-27/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The high and low S-box nibbles are separated for parallel NEON TBL lookups, then shifted and combined. The original bridge code handles the remaining permutation logic.

Assembly entry points: [asm/sbox.S](../../../../vendor/ngcc-opt-aarch64/hash-27/asm/sbox.S).

ISA requirements declared by the configuration: .

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Vedak-512 | [glue/Vedak-512/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-512/CryptHash_AlgorithmInstance.c) |
| Vedak-768 | [asm/sbox768.S](../../../../vendor/ngcc-opt-aarch64/hash-27/asm/sbox768.S)<br>[glue/Vedak-768/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-768/CryptHash_AlgorithmInstance.c) |
| Vedak-1024 | [asm/sbox1024.S](../../../../vendor/ngcc-opt-aarch64/hash-27/asm/sbox1024.S)<br>[glue/Vedak-1024/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-1024/CryptHash_AlgorithmInstance.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
