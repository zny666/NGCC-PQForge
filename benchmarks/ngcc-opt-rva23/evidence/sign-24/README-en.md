# sign-24 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-24/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Sigurd-128 | [auxfunc_Sigurd-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/auxfunc_Sigurd-128_rvv.c)<br>[drng_Sigurd-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/drng_Sigurd-128_rvv.c) |
| Sigurd-256 | [auxfunc_Sigurd-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/auxfunc_Sigurd-256_rvv.c)<br>[drng_Sigurd-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/drng_Sigurd-256_rvv.c) |
| Sigurd-512 | [auxfunc_Sigurd-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/auxfunc_Sigurd-512_rvv.c)<br>[drng_Sigurd-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/drng_Sigurd-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Sigurd-128 | 1.27× | 15 |
| Sigurd-256 | 1.57× | 15 |
| Sigurd-512 | 1.61× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
