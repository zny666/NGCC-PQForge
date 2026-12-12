# NSS-HQC (kem-26) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| HQC-128 | 310.65x | 3 |
| HQC-256 | 398.25x | 3 |
| HQC-384 | 474.20x | 3 |
| HQC-512 | 606.59x | 3 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-26/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Sparse binary ring multiplication uses cyclic shift-XOR of the dense vector for each nonzero bit, duplicating the ring head to read word windows across the tail. Correlations from the fivefold repetition code are combined into a 128-point vector, then a Walsh-Hadamard transform computes RM(1,7) candidates.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-26/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| HQC-128<br>HQC-256<br>HQC-384<br>HQC-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-26/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-26/drng_asm.c)<br>[glue/code_layer.c](../../../../vendor/ngcc-opt-aarch64/kem-26/glue/code_layer.c)<br>[glue/nss_hqc_core.c](../../../../vendor/ngcc-opt-aarch64/kem-26/glue/nss_hqc_core.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
