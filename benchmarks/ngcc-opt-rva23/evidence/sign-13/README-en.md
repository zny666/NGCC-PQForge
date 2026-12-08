# sign-13 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-13/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| GreatWall128f<br>GreatWall192f<br>GreatWall256f | [aes_impl_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/aes_impl_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| GreatWall128f | 3.25× | 15 |
| GreatWall192f | 2.73× | 15 |
| GreatWall256f | 2.65× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
