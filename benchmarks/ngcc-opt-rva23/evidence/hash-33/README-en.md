# hash-33 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-33/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Thunder-512 | [thunder_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_512_rvv.c) |
| Thunder-768 | [thunder_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_768_rvv.c) |
| Thunder-1024 | [thunder_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Thunder-512 | 3.33× | 15 |
| Thunder-768 | 3.36× | 15 |
| Thunder-1024 | 3.28× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.