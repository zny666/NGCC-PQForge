# sign-04 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CEDRUSALPHA-160f | 3.96x | 15 |
| CEDRUSALPHA-160s | 3.99x | 15 |
| CEDRUSALPHA-256f | 4.16x | 15 |
| CEDRUSALPHA-256s | 4.07x | 15 |
| CEDRUSALPHA-384f | 4.32x | 15 |
| CEDRUSALPHA-384s | 4.25x | 15 |
| CEDRUSALPHA-512f | 4.33x | 15 |
| CEDRUSALPHA-512s | 4.28x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-04/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CEDRUSALPHA-160f | [auxfunc_CEDRUSALPHA-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-160f_rvv.c)<br>[drng_CEDRUSALPHA-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-160f_rvv.c) |
| CEDRUSALPHA-160s | [auxfunc_CEDRUSALPHA-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-160s_rvv.c)<br>[drng_CEDRUSALPHA-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-160s_rvv.c) |
| CEDRUSALPHA-256f | [auxfunc_CEDRUSALPHA-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-256f_rvv.c)<br>[drng_CEDRUSALPHA-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-256f_rvv.c) |
| CEDRUSALPHA-256s | [auxfunc_CEDRUSALPHA-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-256s_rvv.c)<br>[drng_CEDRUSALPHA-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-256s_rvv.c) |
| CEDRUSALPHA-384f | [auxfunc_CEDRUSALPHA-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-384f_rvv.c)<br>[drng_CEDRUSALPHA-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-384f_rvv.c) |
| CEDRUSALPHA-384s | [auxfunc_CEDRUSALPHA-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-384s_rvv.c)<br>[drng_CEDRUSALPHA-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-384s_rvv.c) |
| CEDRUSALPHA-512f | [auxfunc_CEDRUSALPHA-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-512f_rvv.c)<br>[drng_CEDRUSALPHA-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-512f_rvv.c) |
| CEDRUSALPHA-512s | [auxfunc_CEDRUSALPHA-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-512s_rvv.c)<br>[drng_CEDRUSALPHA-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-512s_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CEDRUSALPHA-160f | 3.96× | 15 |
| CEDRUSALPHA-160s | 3.99× | 15 |
| CEDRUSALPHA-256f | 4.16× | 15 |
| CEDRUSALPHA-256s | 4.07× | 15 |
| CEDRUSALPHA-384f | 4.32× | 15 |
| CEDRUSALPHA-384s | 4.25× | 15 |
| CEDRUSALPHA-512f | 4.33× | 15 |
| CEDRUSALPHA-512s | 4.28× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
