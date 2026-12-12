# Amoeba (kem-02) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Amoeba128 | 2.20x | 90 |
| Amoeba192 | 2.28x | 90 |
| Amoeba256 | 2.18x | 90 |
| Amoeba384 | 2.17x | 90 |
| Amoeba512 | 2.08x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-02/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The NTT uses eight-lane NEON multiplication and butterflies, packing multiple blocks into vectors for short stages. Signed low-halfword Montgomery correction and the original truncation are preserved; the CPA bridge handles packing and seed prefixes.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-02/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Amoeba128 | [arithmetic/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-02/arithmetic/ntt_neon.c)<br>[glue/Amoeba128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba128/auxfunc.c)<br>[glue/Amoeba128/cpapke.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba128/cpapke.c)<br>[glue/Amoeba128/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba128/drng.c) |
| Amoeba192 | [arithmetic/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-02/arithmetic/ntt_neon.c)<br>[glue/Amoeba192/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba192/auxfunc.c)<br>[glue/Amoeba192/cpapke.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba192/cpapke.c)<br>[glue/Amoeba192/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba192/drng.c) |
| Amoeba256 | [arithmetic/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-02/arithmetic/ntt_neon.c)<br>[glue/Amoeba256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba256/auxfunc.c)<br>[glue/Amoeba256/cpapke.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba256/cpapke.c)<br>[glue/Amoeba256/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba256/drng.c) |
| Amoeba384 | [arithmetic/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-02/arithmetic/ntt_neon.c)<br>[glue/Amoeba384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba384/auxfunc.c)<br>[glue/Amoeba384/cpapke.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba384/cpapke.c)<br>[glue/Amoeba384/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba384/drng.c) |
| Amoeba512 | [arithmetic/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-02/arithmetic/ntt_neon.c)<br>[glue/Amoeba512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba512/auxfunc.c)<br>[glue/Amoeba512/cpapke.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba512/cpapke.c)<br>[glue/Amoeba512/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-02/glue/Amoeba512/drng.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
