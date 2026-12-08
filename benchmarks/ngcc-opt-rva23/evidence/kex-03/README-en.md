# kex-03 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-03/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CreTAKE-K2K-PLAC128 | [auxfunc_CreTAKE-K2K-PLAC128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-PLAC128_rvv.c)<br>[drng_CreTAKE-K2K-PLAC128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-PLAC128_rvv.c) |
| CreTAKE-K2K-PLAC256 | [auxfunc_CreTAKE-K2K-PLAC256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-PLAC256_rvv.c)<br>[drng_CreTAKE-K2K-PLAC256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-PLAC256_rvv.c) |
| CreTAKE-K2K-PLAC512 | [auxfunc_CreTAKE-K2K-PLAC512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-PLAC512_rvv.c)<br>[drng_CreTAKE-K2K-PLAC512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-PLAC512_rvv.c) |
| CreTAKE-K2K-ZEN128 | [auxfunc_CreTAKE-K2K-ZEN128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-ZEN128_rvv.c)<br>[drng_CreTAKE-K2K-ZEN128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-ZEN128_rvv.c) |
| CreTAKE-K2K-ZEN256 | [auxfunc_CreTAKE-K2K-ZEN256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-ZEN256_rvv.c)<br>[drng_CreTAKE-K2K-ZEN256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-ZEN256_rvv.c) |
| CreTAKE-K2K-ZEN512 | [auxfunc_CreTAKE-K2K-ZEN512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-ZEN512_rvv.c)<br>[drng_CreTAKE-K2K-ZEN512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-ZEN512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CreTAKE-K2K-PLAC128 | 1.95× | 15 |
| CreTAKE-K2K-PLAC256 | 1.90× | 15 |
| CreTAKE-K2K-PLAC512 | 2.32× | 15 |
| CreTAKE-K2K-ZEN128 | 1.67× | 15 |
| CreTAKE-K2K-ZEN256 | 1.71× | 15 |
| CreTAKE-K2K-ZEN512 | 1.79× | 15 |
| Parameter | complete_protocol Mean speedup | N |
| --- | ---: | ---: |
| CreTAKE-K2K-PLAC128 | 1.93× | 15 |
| CreTAKE-K2K-PLAC256 | 1.89× | 15 |
| CreTAKE-K2K-PLAC512 | 2.31× | 15 |
| CreTAKE-K2K-ZEN128 | 1.66× | 15 |
| CreTAKE-K2K-ZEN256 | 1.71× | 15 |
| CreTAKE-K2K-ZEN512 | 1.78× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
