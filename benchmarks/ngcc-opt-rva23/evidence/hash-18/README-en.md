# hash-18 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-18/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| MEGASCON-384 | [megascon_384_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_rvv.c) |
| MEGASCON-512 | [megascon_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_rvv.c) |
| MEGASCON-768 | [megascon_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_768_rvv.c) |
| MEGASCON-1024 | [megascon_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MEGASCON-384 | 2.73× | 15 |
| MEGASCON-512 | 2.76× | 15 |
| MEGASCON-768 | 2.58× | 15 |
| MEGASCON-1024 | 2.71× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.