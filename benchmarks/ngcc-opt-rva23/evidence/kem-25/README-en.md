# kem-25 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_1024_1409_ICCS | 1.43x | 15 |
| NEV_1024_3329_ICCS | 1.70x | 15 |
| NEV_1024_769_C_ICCS | 1.38x | 15 |
| NEV_1024_769_ICCS | 1.34x | 15 |
| NEV_2048_1409_ICCS | 1.46x | 15 |
| NEV_2048_3329_ICCS | 1.83x | 15 |
| NEV_2048_769_C_ICCS | 1.52x | 15 |
| NEV_2048_769_ICCS | 1.51x | 15 |
| NEV_512_1409_ICCS | 1.58x | 15 |
| NEV_512_3329_ICCS | 1.94x | 15 |
| NEV_512_769_C_ICCS | 1.41x | 15 |
| NEV_512_769_ICCS | 1.44x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-25/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| NEV_1024_1409_ICCS | [auxfunc_NEV_1024_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_1409_ICCS_rvv.c)<br>[drng_NEV_1024_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_1409_ICCS_rvv.c) |
| NEV_1024_3329_ICCS | [auxfunc_NEV_1024_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_3329_ICCS_rvv.c)<br>[drng_NEV_1024_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_3329_ICCS_rvv.c) |
| NEV_1024_769_C_ICCS | [auxfunc_NEV_1024_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_769_C_ICCS_rvv.c)<br>[drng_NEV_1024_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_769_C_ICCS_rvv.c) |
| NEV_1024_769_ICCS | [auxfunc_NEV_1024_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_769_ICCS_rvv.c)<br>[drng_NEV_1024_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_769_ICCS_rvv.c) |
| NEV_2048_1409_ICCS | [auxfunc_NEV_2048_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_1409_ICCS_rvv.c)<br>[drng_NEV_2048_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_1409_ICCS_rvv.c) |
| NEV_2048_3329_ICCS | [auxfunc_NEV_2048_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_3329_ICCS_rvv.c)<br>[drng_NEV_2048_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_3329_ICCS_rvv.c) |
| NEV_2048_769_C_ICCS | [auxfunc_NEV_2048_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_769_C_ICCS_rvv.c)<br>[drng_NEV_2048_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_769_C_ICCS_rvv.c) |
| NEV_2048_769_ICCS | [auxfunc_NEV_2048_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_769_ICCS_rvv.c)<br>[drng_NEV_2048_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_769_ICCS_rvv.c) |
| NEV_512_1409_ICCS | [auxfunc_NEV_512_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_1409_ICCS_rvv.c)<br>[drng_NEV_512_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_1409_ICCS_rvv.c) |
| NEV_512_3329_ICCS | [auxfunc_NEV_512_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_3329_ICCS_rvv.c)<br>[drng_NEV_512_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_3329_ICCS_rvv.c) |
| NEV_512_769_C_ICCS | [auxfunc_NEV_512_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_769_C_ICCS_rvv.c)<br>[drng_NEV_512_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_769_C_ICCS_rvv.c) |
| NEV_512_769_ICCS | [auxfunc_NEV_512_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_769_ICCS_rvv.c)<br>[drng_NEV_512_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_769_ICCS_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_1024_1409_ICCS | 1.43× | 15 |
| NEV_1024_3329_ICCS | 1.70× | 15 |
| NEV_1024_769_C_ICCS | 1.38× | 15 |
| NEV_1024_769_ICCS | 1.34× | 15 |
| NEV_2048_1409_ICCS | 1.46× | 15 |
| NEV_2048_3329_ICCS | 1.83× | 15 |
| NEV_2048_769_C_ICCS | 1.52× | 15 |
| NEV_2048_769_ICCS | 1.51× | 15 |
| NEV_512_1409_ICCS | 1.58× | 15 |
| NEV_512_3329_ICCS | 1.94× | 15 |
| NEV_512_769_C_ICCS | 1.41× | 15 |
| NEV_512_769_ICCS | 1.44× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
