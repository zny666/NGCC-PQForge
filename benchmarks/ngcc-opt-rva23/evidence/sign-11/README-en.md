# sign-11 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-11/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Flextree-160f | [auxfunc_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-160f_rvv.c)<br>[drng_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-160f_rvv.c) |
| Flextree-160s | [auxfunc_Flextree-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-160s_rvv.c)<br>[drng_Flextree-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-160s_rvv.c) |
| Flextree-256s | [auxfunc_Flextree-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-256s_rvv.c)<br>[drng_Flextree-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-256s_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Flextree-160f | 2.46× | 15 |
| Flextree-160s | 3.90× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
