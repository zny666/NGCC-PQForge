# Mito (kem-23) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Mito-1-128 | 11.41x | 30 |
| Mito-1-256 | 18.47x | 30 |
| Mito-1-512 | 26.08x | 30 |
| Mito-1-E-128 | 10.65x | 30 |
| Mito-1-E-256 | 16.94x | 30 |
| Mito-1-E-512 | 26.95x | 30 |
| Mito-2-E-128 | 13.74x | 30 |
| Mito-2-E-256 | 19.12x | 30 |
| Mito-2-E-512 | 32.54x | 30 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-23/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

GF(2) polynomial multiplication uses word-level Karatsuba with PMULL schoolbook assembly for the base cases, then folds back modulo X^PARAM_N−1. Single-lane SM3 interleaves message scheduling and round computation.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-23/asm/sm3.S), [asm/gf2x_pmull.S](../../../../vendor/ngcc-opt-aarch64/kem-23/asm/gf2x_pmull.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Mito-1-128<br>Mito-1-256<br>Mito-1-512<br>Mito-1-E-128<br>Mito-1-E-256<br>Mito-1-E-512<br>Mito-2-E-128<br>Mito-2-E-256<br>Mito-2-E-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-23/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-23/drng_asm.c)<br>[glue/gf2x_pmull.c](../../../../vendor/ngcc-opt-aarch64/kem-23/glue/gf2x_pmull.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
