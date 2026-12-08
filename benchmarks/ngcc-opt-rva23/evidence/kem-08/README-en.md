# kem-08 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-08/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| BW_KEM_C128 | [auxfunc_BW_KEM_C128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/auxfunc_BW_KEM_C128_rvv.c)<br>[drng_BW_KEM_C128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/drng_BW_KEM_C128_rvv.c) |
| BW_KEM_C256 | [auxfunc_BW_KEM_C256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/auxfunc_BW_KEM_C256_rvv.c)<br>[drng_BW_KEM_C256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/drng_BW_KEM_C256_rvv.c) |
| BW_KEM_C512 | [auxfunc_BW_KEM_C512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/auxfunc_BW_KEM_C512_rvv.c)<br>[drng_BW_KEM_C512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/drng_BW_KEM_C512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BW_KEM_C128 | 1.73× | 15 |
| BW_KEM_C256 | 2.03× | 15 |
| BW_KEM_C512 | 2.35× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
