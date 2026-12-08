# kex-06 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-06/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| MAMBA-NIKE-128<br>MAMBA-NIKE-192<br>MAMBA-NIKE-256<br>MAMBA-NIKE-384<br>MAMBA-NIKE-512 | [poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-06/poly_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MAMBA-NIKE-128 | 2.13× | 15 |
| MAMBA-NIKE-192 | 2.96× | 15 |
| MAMBA-NIKE-256 | 2.90× | 15 |
| MAMBA-NIKE-384 | 2.23× | 15 |
| MAMBA-NIKE-512 | 2.31× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
