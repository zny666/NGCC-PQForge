# kem-34 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-34/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| lwekem128 | [auxfunc_lwekem128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/auxfunc_lwekem128_rvv.c)<br>[drng_lwekem128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/drng_lwekem128_rvv.c) |
| lwekem256 | [auxfunc_lwekem256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/auxfunc_lwekem256_rvv.c)<br>[drng_lwekem256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/drng_lwekem256_rvv.c) |
| lwekem512 | [auxfunc_lwekem512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/auxfunc_lwekem512_rvv.c)<br>[drng_lwekem512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/drng_lwekem512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| lwekem128 | 3.18× | 15 |
| lwekem256 | 3.24× | 15 |
| lwekem512 | 3.92× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
