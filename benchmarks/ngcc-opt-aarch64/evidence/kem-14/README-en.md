# DTRU (kem-14) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| DTRU-1024 | 1.26x | 90 |
| DTRU-1024-PACK_PK | 1.07x | 90 |
| DTRU-1536 | 1.17x | 90 |
| DTRU-1536-PACK_PK | 1.13x | 90 |
| DTRU-2048 | 1.35x | 90 |
| DTRU-2048-PACK_PK | 1.12x | 90 |
| DTRU-648 | 1.40x | 90 |
| DTRU-648-PACK_PK | 1.11x | 90 |
| DTRU-768 | 1.72x | 90 |
| DTRU-768-PACK_PK | 0.89x | 90 |
| DTRU-Light | 1.19x | 90 |
| DTRU-Prime | 1.07x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-14/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Each parameter set integrates eight-lane 16-bit forward/inverse butterflies, mixed-radix stages, and polynomial multiplication; DTRU-Prime uses a separate 32-bit kernel. Each path preserves the original transform tables, reductions, and truncation points.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-14/asm/sm3.S), [asm/butterfly16.S](../../../../vendor/ngcc-opt-aarch64/kem-14/asm/butterfly16.S), [asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/kem-14/asm/arithmetic.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| DTRU-648 | [glue/DTRU-648/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/auxfunc.c)<br>[glue/DTRU-648/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/drng.c)<br>[glue/DTRU-648/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/ntt.c) |
| DTRU-768 | [glue/DTRU-768/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/auxfunc.c)<br>[glue/DTRU-768/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/drng.c)<br>[glue/DTRU-768/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/ntt.c) |
| DTRU-1024 | [glue/DTRU-1024/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/auxfunc.c)<br>[glue/DTRU-1024/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/drng.c)<br>[glue/DTRU-1024/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/ntt.c) |
| DTRU-1536 | [glue/DTRU-1536/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/auxfunc.c)<br>[glue/DTRU-1536/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/drng.c)<br>[glue/DTRU-1536/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/ntt.c) |
| DTRU-2048 | [glue/DTRU-2048/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/auxfunc.c)<br>[glue/DTRU-2048/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/drng.c)<br>[glue/DTRU-2048/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/ntt.c) |
| DTRU-Light | [glue/DTRU-Light/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/auxfunc.c)<br>[glue/DTRU-Light/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/drng.c)<br>[glue/DTRU-Light/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/ntt.c) |
| DTRU-Prime | [glue/DTRU-Prime/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Prime/auxfunc.c)<br>[glue/DTRU-Prime/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Prime/drng.c)<br>[glue/DTRU-Prime/radix_ntt_n1087.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Prime/radix_ntt_n1087.c) |
| DTRU-648-PACK_PK | [glue/DTRU-648-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648-PACK_PK/auxfunc.c)<br>[glue/DTRU-648-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648-PACK_PK/drng.c)<br>[glue/DTRU-648/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/ntt.c) |
| DTRU-768-PACK_PK | [glue/DTRU-768-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768-PACK_PK/auxfunc.c)<br>[glue/DTRU-768-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768-PACK_PK/drng.c)<br>[glue/DTRU-768/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/ntt.c) |
| DTRU-1024-PACK_PK | [glue/DTRU-1024-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024-PACK_PK/auxfunc.c)<br>[glue/DTRU-1024-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024-PACK_PK/drng.c)<br>[glue/DTRU-1024/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/ntt.c) |
| DTRU-1536-PACK_PK | [glue/DTRU-1536-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536-PACK_PK/auxfunc.c)<br>[glue/DTRU-1536-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536-PACK_PK/drng.c)<br>[glue/DTRU-1536/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/ntt.c) |
| DTRU-2048-PACK_PK | [glue/DTRU-2048-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048-PACK_PK/auxfunc.c)<br>[glue/DTRU-2048-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048-PACK_PK/drng.c)<br>[glue/DTRU-2048/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/ntt.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
