# sign-29 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-29/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Tins128<br>Tins256 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-29/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-29/drng_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Tins256 | 2.94× | 15 |
| Tins128 | 2.77× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
