# Galas Signature Scheme (sign-12) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-12/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Binary-field multiplication and squaring use PMULL carryless multiplication with reduction by the original field polynomial. The GF(2^n) and underlying bf interfaces each integrate their corresponding kernels.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/field.S](../../../../vendor/ngcc-opt-aarch64/sign-12/asm/field.S), [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-12/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_PMULL`, `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Galas-160S<br>Galas-160F<br>Galas-256S<br>Galas-256F<br>Galas-384S<br>Galas-384F<br>Galas-512S<br>Galas-512F | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-12/auxfunc_asm.c)<br>[bf_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-12/bf_pmull.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-12/drng_asm.c)<br>[gf2n_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-12/gf2n_pmull.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
