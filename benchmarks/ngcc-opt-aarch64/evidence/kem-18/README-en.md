# LoongKEM (kem-18) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Loong128 | 1.59x | 90 |
| Loong256 | 1.75x | 90 |
| Loong384 | 2.81x | 90 |
| Loong512 | 2.64x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-18/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Signed schoolbook convolution uses NEON widening multiply-accumulate with int32 wraparound to preserve the original integer semantics. Strided matrix dot products use four signed widening accumulators followed by a horizontal sum and final reduction.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-18/asm/sm3.S), [asm/polynomial.S](../../../../vendor/ngcc-opt-aarch64/kem-18/asm/polynomial.S), [asm/matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-18/asm/matrix.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Loong128<br>Loong256<br>Loong384<br>Loong512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-18/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-18/glue/drng.c)<br>[glue/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-18/glue/poly.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
