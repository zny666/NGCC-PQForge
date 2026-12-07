# DOVE (sign-09) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-09/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

GF(256) vector multiply-add and scaling use two 16-entry register tables for the low and high nibbles. NEON lookup handles full 16-byte blocks, 8-byte remainders, and shorter tails read through a local buffer. Dot products use ASIMD byte polynomial multiplication and reduce with the submitted `0x11b` polynomial. Matrix multiplication, Gaussian elimination, column-vector multiplication, and quadratic forms use these primitives.

Shared sources are [blas_neon.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/blas_neon.h), [gf_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/gf_neon.c), and [matrix_dot.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_dot.h). The classic form uses `matrix_classic.c` / `blas_classic.c`; pkc_skc uses `matrix_skc.c` / `blas_skc.c`. The configuration lists every replacement.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-09/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists parameter-specific hash and randomness wrappers. Shared matrix and vector sources follow the two encoding forms above; include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| dove_classic_128 | [glue/dove_classic_128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_128/auxfunc.c)<br>[glue/dove_classic_128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_128/drng.c) |
| dove_classic_256 | [glue/dove_classic_256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_256/auxfunc.c)<br>[glue/dove_classic_256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_256/drng.c) |
| dove_classic_512 | [glue/dove_classic_512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_512/auxfunc.c)<br>[glue/dove_classic_512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_512/drng.c) |
| dove_pkc_skc_128 | [glue/dove_pkc_skc_128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_128/auxfunc.c)<br>[glue/dove_pkc_skc_128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_128/drng.c) |
| dove_pkc_skc_256 | [glue/dove_pkc_skc_256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_256/auxfunc.c)<br>[glue/dove_pkc_skc_256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_256/drng.c) |
| dove_pkc_skc_512 | [glue/dove_pkc_skc_512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_512/auxfunc.c)<br>[glue/dove_pkc_skc_512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_512/drng.c) |

## Performance Data

The baseline is the AArch64 implementation adopted at the start of this optimization. Three alternating paired batches contain three samples per side, using a 56-byte message and one thread per API operation. End-to-end time sums keygen, sign, and verify. All six WALL mean and median speedups exceed 1.5×.

| Parameter | Samples per side | Mean speedup | Median speedup |
| --- | ---: | ---: | ---: |
| dove_classic_128 | 9 | 2.9812× | 3.0898× |
| dove_classic_256 | 9 | 4.5743× | 4.4575× |
| dove_classic_512 | 9 | 7.2976× | 7.7711× |
| dove_pkc_skc_128 | 9 | 3.0299× | 3.0139× |
| dove_pkc_skc_256 | 9 | 4.4249× | 4.3450× |
| dove_pkc_skc_512 | 9 | 7.3450× | 7.3123× |

Each parameter passed 449 native differential cases covering all 65,536 GF(256) multiplication pairs and varying dot-product and matrix-vector lengths. Paired public-output checks matched. The parent audit reread raw samples and verified build records, module hashes, and the complete source dependency closure.

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
