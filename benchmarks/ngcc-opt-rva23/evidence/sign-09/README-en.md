# sign-09 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-09/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| dove_classic_128<br>dove_classic_256<br>dove_pkc_skc_128<br>dove_pkc_skc_256 | [gf256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/gf256_rvv.c) · [blas_matrix_ref_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/blas_matrix_ref_rvv.c) · [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/drng_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| dove_classic_128 | 2.71× | 15 |
| dove_pkc_skc_128 | 2.78× | 15 |
| dove_classic_256 | 4.68× | 15 |
| dove_pkc_skc_256 | 4.40× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
