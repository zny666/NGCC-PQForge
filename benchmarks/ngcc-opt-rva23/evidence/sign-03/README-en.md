# sign-03 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CEDRUSC-160f | 4.15x | 15 |
| CEDRUSC-160s | 3.96x | 15 |
| CEDRUSC-256f | 4.38x | 15 |
| CEDRUSC-256s | 4.30x | 15 |
| CEDRUSC-384f | 4.41x | 15 |
| CEDRUSC-384s | 4.49x | 15 |
| CEDRUSC-512f | 4.33x | 15 |
| CEDRUSC-512s | 4.38x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-03/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CEDRUSC-160f | [auxfunc_CEDRUSC-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-160f_rvv.c)<br>[drng_CEDRUSC-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-160f_rvv.c) |
| CEDRUSC-160s | [auxfunc_CEDRUSC-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-160s_rvv.c)<br>[drng_CEDRUSC-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-160s_rvv.c) |
| CEDRUSC-256f | [auxfunc_CEDRUSC-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-256f_rvv.c)<br>[drng_CEDRUSC-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-256f_rvv.c) |
| CEDRUSC-256s | [auxfunc_CEDRUSC-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-256s_rvv.c)<br>[drng_CEDRUSC-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-256s_rvv.c) |
| CEDRUSC-384f | [auxfunc_CEDRUSC-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-384f_rvv.c)<br>[drng_CEDRUSC-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-384f_rvv.c) |
| CEDRUSC-384s | [auxfunc_CEDRUSC-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-384s_rvv.c)<br>[drng_CEDRUSC-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-384s_rvv.c) |
| CEDRUSC-512f | [auxfunc_CEDRUSC-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-512f_rvv.c)<br>[drng_CEDRUSC-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-512f_rvv.c) |
| CEDRUSC-512s | [auxfunc_CEDRUSC-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-512s_rvv.c)<br>[drng_CEDRUSC-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-512s_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CEDRUSC-160f | 4.15× | 15 |
| CEDRUSC-160s | 3.96× | 15 |
| CEDRUSC-256f | 4.38× | 15 |
| CEDRUSC-256s | 4.30× | 15 |
| CEDRUSC-384f | 4.41× | 15 |
| CEDRUSC-384s | 4.49× | 15 |
| CEDRUSC-512f | 4.33× | 15 |
| CEDRUSC-512s | 4.38× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
