# sign-31 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-31/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| TSUOV_128<br>TSUOV_256<br>TSUOV_512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-31/auxfunc_rvv.c)<br>[tsuov_core_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-31/tsuov_core_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TSUOV_128 | 2.02× | 24 |
| TSUOV_256 | 2.24× | 24 |
| TSUOV_512 | 2.62× | 24 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
