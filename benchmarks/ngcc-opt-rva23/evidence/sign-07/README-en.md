# sign-07 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CS-128 | 2.15x | 15 |
| CS-256 | 2.59x | 15 |
| CS-512 | 2.91x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-07/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CS-128 | [auxfunc_CS-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-07/auxfunc_CS-128_rvv.c)<br>[drng_CS-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-07/drng_CS-128_rvv.c) |
| CS-256 | [auxfunc_CS-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-07/auxfunc_CS-256_rvv.c)<br>[drng_CS-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-07/drng_CS-256_rvv.c) |
| CS-512 | [auxfunc_CS-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-07/auxfunc_CS-512_rvv.c)<br>[drng_CS-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-07/drng_CS-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CS-128 | 2.15× | 15 |
| CS-256 | 2.59× | 15 |
| CS-512 | 2.91× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
