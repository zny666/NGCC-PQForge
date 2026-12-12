# Rhyme (sign-22) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Rhyme-SHAKE-128 | 5.32x | 30 |
| Rhyme-SHAKE-256 | 4.13x | 30 |
| Rhyme-SHAKE-384 | 2.71x | 30 |
| Rhyme-SHAKE-512 | 3.31x | 30 |
| Rhyme-SM3-128 | 3.76x | 30 |
| Rhyme-SM3-256 | 3.44x | 30 |
| Rhyme-SM3-384 | 2.41x | 30 |
| Rhyme-SM3-512 | 2.80x | 30 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-22/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The key-generation NTT replaces 64-bit remainders in butterflies with Barrett reduction and precomputes twiddles cached by prime. Gaussian elimination batches inversion by column, combining per-NTT-point inversions into one inversion per column.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-22/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Rhyme-SHAKE-128 | [glue/Rhyme-SHAKE-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-128/auxfunc.c)<br>[glue/Rhyme-SHAKE-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-128/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SHAKE-256 | [glue/Rhyme-SHAKE-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-256/auxfunc.c)<br>[glue/Rhyme-SHAKE-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-256/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SHAKE-384 | [glue/Rhyme-SHAKE-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-384/auxfunc.c)<br>[glue/Rhyme-SHAKE-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-384/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SHAKE-512 | [glue/Rhyme-SHAKE-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-512/auxfunc.c)<br>[glue/Rhyme-SHAKE-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-512/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-128 | [glue/Rhyme-SM3-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-128/auxfunc.c)<br>[glue/Rhyme-SM3-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-128/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-256 | [glue/Rhyme-SM3-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-256/auxfunc.c)<br>[glue/Rhyme-SM3-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-256/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-384 | [glue/Rhyme-SM3-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-384/auxfunc.c)<br>[glue/Rhyme-SM3-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-384/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-512 | [glue/Rhyme-SM3-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-512/auxfunc.c)<br>[glue/Rhyme-SM3-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-512/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
