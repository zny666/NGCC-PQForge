# sign-11 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-11/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Flextree-160f<br>Flextree-160s<br>Flextree-256f<br>Flextree-256s<br>Flextree-384f<br>Flextree-384s<br>Flextree-512f<br>Flextree-512s | `auxfunc_<param>_rvv.c` + `drng_<param>_rvv.c` (e.g. [auxfunc_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-160f_rvv.c) · [drng_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-160f_rvv.c)) |

All eight parameters' reference `auxfunc.c`/`drng.c` are **byte-identical**, and so is the glue; it is copied per parameter name only to satisfy the layout check (every `.c` must be referenced by the config). The hot spot is SM3 inside `drng.c`, delegated to the shared hardware kernel [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh).

End-to-end mean speedup against the same-platform reference baseline (ratio of the sums of operation means):
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Flextree-160f | 2.46x | 15 |
| Flextree-160s | 3.90x | 15 |
| Flextree-384f | 4.28x | 3 |
| Flextree-512f | 4.28x | 3 |
| Flextree-384s | 4.20x | 3 |
| Flextree-256s | 4.08x | 3 |
| Flextree-512s | 4.03x | 3 |
| Flextree-256f | 3.93x | 3 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
