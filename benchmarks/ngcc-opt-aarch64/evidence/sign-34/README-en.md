# YuanYang.DSA (sign-34) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| yuanyang-1024 | 1.22x | 30 |
| yuanyang-2048 | 1.26x | 30 |
| yuanyang-512 | 1.10x | 30 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-34/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

NTTs for the two signature moduli use canonical 31-bit Montgomery assembly. Stages are unrolled by parameter set, and the final inverse-transform butterflies for 1024/2048 are fused with normalization.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-34/asm/sm3.S), [asm/ntt.S](../../../../vendor/ngcc-opt-aarch64/sign-34/asm/ntt.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| yuanyang-512 | [glue/yuanyang-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-512/auxfunc.c)<br>[glue/yuanyang-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-512/drng.c)<br>[glue/yuanyang-512/ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-512/ntt.c)<br>[glue/yuanyang-512/sign_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-512/sign_ntt.c) |
| yuanyang-1024 | [glue/yuanyang-1024/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-1024/auxfunc.c)<br>[glue/yuanyang-1024/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-1024/drng.c)<br>[glue/yuanyang-1024/ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-1024/ntt.c)<br>[glue/yuanyang-1024/sign_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-1024/sign_ntt.c) |
| yuanyang-2048 | [glue/yuanyang-2048/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-2048/auxfunc.c)<br>[glue/yuanyang-2048/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-2048/drng.c)<br>[glue/yuanyang-2048/ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-2048/ntt.c)<br>[glue/yuanyang-2048/sign_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-34/glue/yuanyang-2048/sign_ntt.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
