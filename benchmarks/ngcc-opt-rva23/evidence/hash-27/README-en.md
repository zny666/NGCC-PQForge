# hash-27 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-27/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Vedak-512<br>Vedak-768<br>Vedak-1024 | [vedak_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-27/vedak_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Vedak-1024 | 5.52× | 90 |
| Vedak-512 | 5.51× | 90 |
| Vedak-768 | 5.50× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
