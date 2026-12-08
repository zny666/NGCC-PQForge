# sign-23 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-23/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| SHUTTLE-128 | [auxfunc_SHUTTLE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-23/auxfunc_SHUTTLE-128_rvv.c)<br>[drng_SHUTTLE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-23/drng_SHUTTLE-128_rvv.c) |
| SHUTTLE-256 | [auxfunc_SHUTTLE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-23/auxfunc_SHUTTLE-256_rvv.c)<br>[drng_SHUTTLE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-23/drng_SHUTTLE-256_rvv.c) |
| SHUTTLE-512 | [auxfunc_SHUTTLE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-23/auxfunc_SHUTTLE-512_rvv.c)<br>[drng_SHUTTLE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-23/drng_SHUTTLE-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| SHUTTLE-128 | 2.28× | 15 |
| SHUTTLE-256 | 2.25× | 15 |
| SHUTTLE-512 | 2.12× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
