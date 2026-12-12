# QUBE (kem-33) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| qube-128 | 1.21x | 90 |
| qube-192 | 1.21x | 90 |
| qube-256 | 0.56x | 90 |
| qube-384 | 0.45x | 90 |
| qube-512 | 0.68x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-33/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-33/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| qube-128<br>qube-192<br>qube-256<br>qube-384<br>qube-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-33/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-33/drng_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.


## Further optimization of the adopted implementation

Sparse ring multiplication splits circular rotation into two contiguous spans and accumulates with NEON 64-bit shifts and XORs, preserving the final-word mask and duplicate-support XOR semantics.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| qube-512 | 2.054× | 2.112× | 90 |
| qube-384 | 1.794× | 1.799× | 90 |
| qube-256 | 1.745× | 1.644× | 90 |

Sources: [gf2x_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-33/gf2x_neon.c).

Each of the three parameters passed 70 ASan/UBSan comparisons covering zero weight, repeated support, random inputs and 0/63/64/ring-tail boundaries.

Ratios compare with the published AArch64 implementation at task start. Apple M4 Pro/macOS, one thread, no CPU pinning, three alternating-order batches per side, serial formal measurements and 56-byte messages. End-to-end sums the three API times in each sample. The final CSV directly contains the adopted µs data and cycles estimated at 4.5 GHz.

Full paired API comparisons passed 36 cases checking output bytes, lengths, statuses and DRNG; all 3 full parameter-specific KATs passed.

Complete evidence is retained at `<cache>/pqforge-arm-optimization/qube-pike-trine`: `final/kem-33/<parameter>/receipt.json`, `optimized/kem-33/kem-33.build.json`, `baseline.json`, `api-diff.json` and `kat.json`. SHA-256 binds sources, modules, KAT artifacts and raw samples.
