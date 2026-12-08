# kem-38 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-38/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| UVW-KEM-128 | [KEM_AlgorithmInstance_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/KEM_AlgorithmInstance_128.c) · [list_decoding_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/list_decoding_128.c) · [gf_math_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/gf_math_128.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| UVW-KEM-128 | 1.69× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.