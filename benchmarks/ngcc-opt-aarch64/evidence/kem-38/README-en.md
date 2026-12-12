# UVW Key Encapsulation Mechanism (kem-38) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| UVW-KEM-128 | 4.67x | 5 |
| UVW-KEM-256 | 4.34x | 5 |
| UVW-KEM-512 | 5.02x | 5 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-38/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Prime-field matrix dot products use 32/64-bit accumulation assembly, and polynomial evaluation in list decoding uses a Horner kernel. Each security level selects its corresponding implementation through the configuration.

Assembly entry points: [asm/prime_field.S](../../../../vendor/ngcc-opt-aarch64/kem-38/asm/prime_field.S), [asm/prime_matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-38/asm/prime_matrix.S), [asm/prime_poly.S](../../../../vendor/ngcc-opt-aarch64/kem-38/asm/prime_poly.S).

ISA requirements declared by the configuration: `AdvSIMD`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| UVW-KEM-128 | [gf_math_128_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/gf_math_128_asm.c)<br>[kem_instance_128_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/kem_instance_128_asm.c)<br>[list_decoding_128_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/list_decoding_128_asm.c) |
| UVW-KEM-256 | [gf_math_256_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/gf_math_256_asm.c)<br>[kem_instance_256_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/kem_instance_256_asm.c)<br>[list_decoding_256_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/list_decoding_256_asm.c) |
| UVW-KEM-512 | [gf_math_512_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/gf_math_512_asm.c)<br>[kem_instance_512_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/kem_instance_512_asm.c)<br>[list_decoding_512_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/list_decoding_512_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
