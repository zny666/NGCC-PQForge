# sign-20 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| QingLuan-128 | 1.65x | 15 |
| QingLuan-256 | 2.16x | 15 |
| QingLuan-384 | 2.26x | 15 |
| QingLuan-512 | 2.33x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-20/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| QingLuan-128 | [auxfunc_QingLuan-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-128_rvv.c)<br>[drng_QingLuan-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-128_rvv.c) |
| QingLuan-256 | [auxfunc_QingLuan-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-256_rvv.c)<br>[drng_QingLuan-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-256_rvv.c) |
| QingLuan-384 | [auxfunc_QingLuan-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-384_rvv.c)<br>[drng_QingLuan-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-384_rvv.c) |
| QingLuan-512 | [auxfunc_QingLuan-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-512_rvv.c)<br>[drng_QingLuan-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| QingLuan-128 | 1.65× | 15 |
| QingLuan-256 | 2.16× | 15 |
| QingLuan-384 | 2.26× | 15 |
| QingLuan-512 | 2.33× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
