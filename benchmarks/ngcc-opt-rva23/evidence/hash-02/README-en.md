# hash-02 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-02/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| AXIS-512 | [axis_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-02/axis_512_rvv.c) |
| AXIS-768 | [axis_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-02/axis_768_rvv.c) |
| AXIS-1024 | [axis_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-02/axis_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| AXIS-1024 | 3.06× | 90 |
| AXIS-512 | 3.43× | 90 |
| AXIS-768 | 2.76× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
