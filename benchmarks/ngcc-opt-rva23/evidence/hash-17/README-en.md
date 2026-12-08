# hash-17 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-17/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| MasterCube-512 | [mcube_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-17/mcube_512_rvv.c) |
| MasterCube-768 | [mcube_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-17/mcube_768_rvv.c) |
| MasterCube-1024 | [mcube_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-17/mcube_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MasterCube-1024 | 5.25× | 90 |
| MasterCube-512 | 5.22× | 90 |
| MasterCube-768 | 5.24× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
