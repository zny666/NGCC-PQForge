# kem-33 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-33/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| qube-128 | [auxfunc_qube-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-128_rvv.c)<br>[drng_qube-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-128_rvv.c)<br>[gf8_qube-128.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-128.c) |
| qube-192 | [auxfunc_qube-192_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-192_rvv.c)<br>[drng_qube-192_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-192_rvv.c)<br>[gf8_qube-192.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-192.c) |
| qube-256 | [auxfunc_qube-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-256_rvv.c)<br>[drng_qube-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-256_rvv.c)<br>[gf8_qube-256.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-256.c) |
| qube-384 | [auxfunc_qube-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-384_rvv.c)<br>[drng_qube-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-384_rvv.c)<br>[gf8_qube-384.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-384.c) |
| qube-512 | [auxfunc_qube-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-512_rvv.c)<br>[drng_qube-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-512_rvv.c)<br>[gf8_qube-512.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-512.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| qube-256 | 3.17× | 15 |
| qube-192 | 2.85× | 15 |
| qube-128 | 2.57× | 15 |
| qube-384 | 2.39× | 15 |
| qube-512 | 2.37× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
