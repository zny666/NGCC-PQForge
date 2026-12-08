# hash-26 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-26/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CHIME-512 | [chime_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-26/chime_512_rvv.c) |
| CHIME-1024 | [chime_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-26/chime_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CHIME-1024 | 5.28× | 90 |
| CHIME-512 | 4.87× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
