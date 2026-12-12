# COMPASS-SIG (sign-06) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| COMPASS-SIG-128 | 3.75x | 90 |
| COMPASS-SIG-256 | 3.97x | 90 |
| COMPASS-SIG-384 | 2.20x | 90 |
| COMPASS-SIG-512 | 2.26x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-06/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The NTT and pointwise multiplication use an exact signed 2^32 Montgomery NEON core. Matrix generation produces four SM3 streams on demand and transposes the digests; SIG-384 uses vector rejection sampling, and SIG-128 uses vector norm checks.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-06/asm/sm3.S), [asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/sign-06/asm/arithmetic.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| COMPASS-SIG-128 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/drng_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/ntt_asm.c)<br>[poly_norm_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/poly_norm_asm.c) |
| COMPASS-SIG-256<br>COMPASS-SIG-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/drng_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/ntt_asm.c)<br>[poly_stream_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/poly_stream_asm.c) |
| COMPASS-SIG-384 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/drng_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/ntt_asm.c)<br>[poly_rejection_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-06/poly_rejection_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
