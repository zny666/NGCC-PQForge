# C-Multi-UR-AG (kem-10) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CMultiURAG-128 | 19.25x | 30 |
| CMultiURAG-256 | 30.37x | 30 |
| CMultiURAG-512 | 36.96x | 30 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-10/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Multiplication in parameter fields such as GF(2^79) and GF(2^127) uses PMULL and sparse modulus-polynomial reduction. Field multiplication is also inlined into matrix multiplication and q-polynomial hotspots.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-10/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`, `FEAT_PMULL`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| CMultiURAG-128 | [glue/CMultiURAG-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-128/auxfunc.c)<br>[glue/CMultiURAG-128/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-128/drng.c)<br>[glue/CMultiURAG-128/qpoly.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-128/qpoly.c)<br>[glue/CMultiURAG-128/rbc_elt.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-128/rbc_elt.c)<br>[glue/CMultiURAG-128/rbc_mat.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-128/rbc_mat.c) |
| CMultiURAG-256 | [glue/CMultiURAG-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-256/auxfunc.c)<br>[glue/CMultiURAG-256/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-256/drng.c)<br>[glue/CMultiURAG-256/qpoly.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-256/qpoly.c)<br>[glue/CMultiURAG-256/rbc_elt.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-256/rbc_elt.c)<br>[glue/CMultiURAG-256/rbc_mat.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-256/rbc_mat.c) |
| CMultiURAG-512 | [glue/CMultiURAG-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-512/auxfunc.c)<br>[glue/CMultiURAG-512/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-512/drng.c)<br>[glue/CMultiURAG-512/qpoly.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-512/qpoly.c)<br>[glue/CMultiURAG-512/rbc_elt.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-512/rbc_elt.c)<br>[glue/CMultiURAG-512/rbc_mat.c](../../../../vendor/ngcc-opt-aarch64/kem-10/glue/CMultiURAG-512/rbc_mat.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
