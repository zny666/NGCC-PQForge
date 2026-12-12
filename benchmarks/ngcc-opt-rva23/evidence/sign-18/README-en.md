# sign-18 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Origami-128 | 2.49x | 15 |
| Origami-256 | 3.75x | 15 |
| Origami-384 | 2.54x | 15 |
| Origami-512 | 1.43x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-18/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Origami-128 | [auxfunc_Origami-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-128_rvv.c)<br>[drng_Origami-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-128_rvv.c) |
| Origami-256 | [auxfunc_Origami-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-256_rvv.c)<br>[drng_Origami-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-256_rvv.c) |
| Origami-384 | [auxfunc_Origami-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-384_rvv.c)<br>[drng_Origami-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-384_rvv.c) |
| Origami-512 | [auxfunc_Origami-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-512_rvv.c)<br>[drng_Origami-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Origami-128 | 2.49× | 15 |
| Origami-256 | 3.75× | 15 |
| Origami-384 | 2.54× | 15 |
| Origami-512 | 1.43× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
