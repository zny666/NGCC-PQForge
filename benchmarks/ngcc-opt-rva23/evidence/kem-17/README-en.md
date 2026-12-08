# kem-17 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-17/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| hep-qc-1 | [auxfunc_hep-qc-1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-1_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-1_rvv.c) |
| hep-qc-3 | [auxfunc_hep-qc-3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-3_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-3_rvv.c) |
| hep-qc-5 | [auxfunc_hep-qc-5_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-5_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-5_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-5_rvv.c) |
| hep-qc-7 | [auxfunc_hep-qc-7_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-7_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-7_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-7_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| hep-qc-1 | 3.94× | 15 |
| hep-qc-3 | 3.55× | 15 |
| hep-qc-5 | 3.18× | 15 |
| hep-qc-7 | 1.56× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
