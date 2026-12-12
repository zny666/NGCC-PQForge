# sign-10 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Facto-DSA-128 | 1.32x | 15 |
| Facto-DSA-256 | 1.20x | 15 |
| Facto-DSA-512 | 1.20x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-10/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Facto-DSA-128 | [SIG_Facto-DSA-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/SIG_Facto-DSA-128_rvv.c)<br>[auxfunc_Facto-DSA-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/auxfunc_Facto-DSA-128_rvv.c)<br>[drng_Facto-DSA-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/drng_Facto-DSA-128_rvv.c) |
| Facto-DSA-256 | [SIG_Facto-DSA-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/SIG_Facto-DSA-256_rvv.c)<br>[auxfunc_Facto-DSA-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/auxfunc_Facto-DSA-256_rvv.c)<br>[drng_Facto-DSA-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/drng_Facto-DSA-256_rvv.c) |
| Facto-DSA-512 | [SIG_Facto-DSA-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/SIG_Facto-DSA-512_rvv.c)<br>[auxfunc_Facto-DSA-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/auxfunc_Facto-DSA-512_rvv.c)<br>[drng_Facto-DSA-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/drng_Facto-DSA-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Facto-DSA-128 | 1.32× | 15 |
| Facto-DSA-256 | 1.20× | 15 |
| Facto-DSA-512 | 1.20× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
