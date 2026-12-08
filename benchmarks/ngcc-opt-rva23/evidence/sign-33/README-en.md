# sign-33 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-33/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| vdoo_256 | [rvv_blas_comm_vdoo_256.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_blas_comm_vdoo_256.c)<br>[rvv_parallel_matrix_op_vdoo_256.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_parallel_matrix_op_vdoo_256.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| vdoo_256 | 1.42× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
