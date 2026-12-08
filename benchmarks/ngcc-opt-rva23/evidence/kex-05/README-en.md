# kex-05 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-05/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| LoomKEX-128 | [auxfunc_LoomKEX-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-05/auxfunc_LoomKEX-128_rvv.c)<br>[drng_LoomKEX-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-05/drng_LoomKEX-128_rvv.c) |
| LoomKEX-256 | [auxfunc_LoomKEX-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-05/auxfunc_LoomKEX-256_rvv.c)<br>[drng_LoomKEX-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-05/drng_LoomKEX-256_rvv.c) |
| LoomKEX-512 | [auxfunc_LoomKEX-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-05/auxfunc_LoomKEX-512_rvv.c)<br>[drng_LoomKEX-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-05/drng_LoomKEX-512_rvv.c) |
| Parameter | complete_protocol Mean speedup | N |
| --- | ---: | ---: |
| LoomKEX-128 | 2.16× | 15 |
| LoomKEX-256 | 2.44× | 15 |
| LoomKEX-512 | 2.09× | 15 |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| LoomKEX-128 | 2.16× | 15 |
| LoomKEX-256 | 2.44× | 15 |
| LoomKEX-512 | 2.09× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
