# sign-15 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-15/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| lwrdsa128 | [auxfunc_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa128_rvv.c)<br>[drng_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa128_rvv.c) |
| lwrdsa192 | [auxfunc_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa192_rvv.c)<br>[drng_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa192_rvv.c) |
| lwrdsa256 | [auxfunc_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa256_rvv.c)<br>[drng_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa256_rvv.c) |
| lwrdsa512 | [auxfunc_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa512_rvv.c)<br>[drng_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| lwrdsa128 | 1.99× | 15 |
| lwrdsa192 | 2.69× | 15 |
| lwrdsa256 | 1.40× | 15 |
| lwrdsa512 | 1.55× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
