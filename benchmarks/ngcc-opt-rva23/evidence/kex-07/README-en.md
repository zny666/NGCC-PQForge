# kex-07 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-07/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| NEV_AKE_1024_1409 | [auxfunc_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_1409_rvv.c)<br>[drng_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_1409_rvv.c) |
| NEV_AKE_1024_769 | [auxfunc_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_rvv.c)<br>[drng_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_rvv.c) |
| NEV_AKE_1024_769_C | [auxfunc_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_C_rvv.c)<br>[drng_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_C_rvv.c) |
| NEV_AKE_2048_1409 | [auxfunc_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_1409_rvv.c)<br>[drng_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_1409_rvv.c) |
| NEV_AKE_2048_769 | [auxfunc_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_rvv.c)<br>[drng_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_rvv.c) |
| NEV_AKE_2048_769_C | [auxfunc_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_C_rvv.c)<br>[drng_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_C_rvv.c) |
| NEV_AKE_512_1409 | [auxfunc_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_1409_rvv.c)<br>[drng_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_1409_rvv.c) |
| NEV_AKE_512_769 | [auxfunc_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_rvv.c)<br>[drng_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_rvv.c) |
| NEV_AKE_512_769_C | [auxfunc_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_C_rvv.c)<br>[drng_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_C_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.67× | 15 |
| NEV_AKE_1024_769 | 1.62× | 15 |
| NEV_AKE_1024_769_C | 1.56× | 15 |
| NEV_AKE_2048_1409 | 1.86× | 15 |
| NEV_AKE_2048_769 | 1.90× | 15 |
| NEV_AKE_2048_769_C | 1.83× | 15 |
| NEV_AKE_512_1409 | 1.87× | 15 |
| NEV_AKE_512_769 | 1.71× | 15 |
| NEV_AKE_512_769_C | 1.61× | 15 |
| Parameter | complete_protocol Mean speedup | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.66× | 15 |
| NEV_AKE_1024_769 | 1.61× | 15 |
| NEV_AKE_1024_769_C | 1.55× | 15 |
| NEV_AKE_2048_1409 | 1.86× | 15 |
| NEV_AKE_2048_769 | 1.90× | 15 |
| NEV_AKE_2048_769_C | 1.83× | 15 |
| NEV_AKE_512_1409 | 1.85× | 15 |
| NEV_AKE_512_769 | 1.69× | 15 |
| NEV_AKE_512_769_C | 1.59× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
