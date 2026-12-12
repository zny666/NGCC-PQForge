# DARTS (sign-08) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| DARTS128 | 2.59x | 90 |
| DARTS256 | 2.76x | 90 |
| DARTS512 | 2.78x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-08/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

All three parameter sets integrate 32-bit NEON forward/inverse NTTs, pointwise multiplication, and polynomial arithmetic. Both low-word Montgomery correction and widening multiplication preserve signed int32 semantics.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/sign-08/asm/arithmetic.S), [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-08/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| DARTS128 | [DARTS128/ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/DARTS128/ntt_asm.c)<br>[DARTS128/poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/DARTS128/poly_asm.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/drng_asm.c) |
| DARTS256 | [DARTS256/ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/DARTS256/ntt_asm.c)<br>[DARTS256/poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/DARTS256/poly_asm.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/drng_asm.c) |
| DARTS512 | [DARTS512/ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/DARTS512/ntt_asm.c)<br>[DARTS512/poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/DARTS512/poly_asm.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-08/drng_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
