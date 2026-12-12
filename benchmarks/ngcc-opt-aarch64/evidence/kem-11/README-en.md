# COMPASS-KEM (kem-11) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| COMPASS-KEM-128 | 13.84x | 90 |
| COMPASS-KEM-256 | 21.99x | 90 |
| COMPASS-KEM-384 | 9.45x | 90 |
| COMPASS-KEM-512 | 10.72x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-11/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse NTTs, base multiplication, and polynomial arithmetic use NEON while preserving exact signed 2^16 Montgomery semantics. Matrix generation produces four SM3 streams on demand and transposes their digests; KEM-512 additionally uses NEON rejection sampling.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-11/asm/sm3.S), [asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/kem-11/asm/arithmetic.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| COMPASS-KEM-128<br>COMPASS-KEM-256<br>COMPASS-KEM-384 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/drng_asm.c)<br>[indcpa_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/indcpa_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/ntt_asm.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/poly_asm.c) |
| COMPASS-KEM-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/drng_asm.c)<br>[indcpa_rejection_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/indcpa_rejection_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/ntt_asm.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-11/poly_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
