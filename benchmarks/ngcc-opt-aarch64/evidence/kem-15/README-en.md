# FLIT (kem-15) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| FLIT128_REF | 1.46x | 30 |
| FLIT256_REF | 1.89x | 30 |
| FLIT512_REF | 1.86x | 30 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-15/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse NTTs, polynomial freeze, addition, subtraction, and Montgomery conversion use eight-lane NEON. F2 polynomials are packed into 64-bit words; PMULL accelerates truncated multiplication, Newton doubling performs inversion, and word-level ring multiplication supports decoding.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-15/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| FLIT128_REF | [glue/FLIT128_REF/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT128_REF/auxfunc.c)<br>[glue/FLIT128_REF/decode.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT128_REF/decode.c)<br>[glue/FLIT128_REF/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT128_REF/drng.c)<br>[glue/FLIT128_REF/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT128_REF/ntt.c)<br>[glue/FLIT128_REF/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT128_REF/poly.c) |
| FLIT256_REF | [glue/FLIT256_REF/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT256_REF/auxfunc.c)<br>[glue/FLIT256_REF/decode.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT256_REF/decode.c)<br>[glue/FLIT256_REF/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT256_REF/drng.c)<br>[glue/FLIT256_REF/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT256_REF/ntt.c)<br>[glue/FLIT256_REF/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT256_REF/poly.c) |
| FLIT512_REF | [glue/FLIT512_REF/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT512_REF/auxfunc.c)<br>[glue/FLIT512_REF/decode.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT512_REF/decode.c)<br>[glue/FLIT512_REF/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT512_REF/drng.c)<br>[glue/FLIT512_REF/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT512_REF/ntt.c)<br>[glue/FLIT512_REF/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-15/glue/FLIT512_REF/poly.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
