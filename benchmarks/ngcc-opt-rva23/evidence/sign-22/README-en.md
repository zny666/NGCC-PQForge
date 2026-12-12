# sign-22 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Rhyme-SHAKE-128 | 1.52x | 15 |
| Rhyme-SHAKE-256 | 1.14x | 15 |
| Rhyme-SHAKE-384 | 1.34x | 15 |
| Rhyme-SHAKE-512 | 0.92x | 15 |
| Rhyme-SM3-128 | 1.30x | 15 |
| Rhyme-SM3-256 | 1.90x | 15 |
| Rhyme-SM3-384 | 2.75x | 15 |
| Rhyme-SM3-512 | 1.63x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-22/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Rhyme-SHAKE-128 | [auxfunc_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-128_rvv.c)<br>[drng_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-128_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-128_rvv.c)<br>[kg_solver_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-128_rvv.c) |
| Rhyme-SHAKE-256 | [auxfunc_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-256_rvv.c)<br>[drng_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-256_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-256_rvv.c)<br>[kg_solver_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-256_rvv.c) |
| Rhyme-SHAKE-384 | [auxfunc_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-384_rvv.c)<br>[drng_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-384_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-384_rvv.c)<br>[kg_solver_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-384_rvv.c) |
| Rhyme-SHAKE-512 | [auxfunc_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-512_rvv.c)<br>[drng_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-512_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-512_rvv.c)<br>[kg_solver_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-512_rvv.c) |
| Rhyme-SM3-128 | [auxfunc_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-128_rvv.c)<br>[drng_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-128_rvv.c)<br>[kg_ntt_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-128_rvv.c)<br>[kg_solver_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-128_rvv.c) |
| Rhyme-SM3-256 | [auxfunc_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-256_rvv.c)<br>[drng_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-256_rvv.c)<br>[kg_ntt_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-256_rvv.c)<br>[kg_solver_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-256_rvv.c) |
| Rhyme-SM3-384 | [auxfunc_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-384_rvv.c)<br>[drng_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-384_rvv.c)<br>[kg_ntt_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-384_rvv.c)<br>[kg_solver_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-384_rvv.c) |
| Rhyme-SM3-512 | [auxfunc_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-512_rvv.c)<br>[drng_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-512_rvv.c)<br>[kg_ntt_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-512_rvv.c)<br>[kg_solver_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Rhyme-SHAKE-128 | 1.52× | 15 |
| Rhyme-SHAKE-256 | 1.14× | 15 |
| Rhyme-SHAKE-384 | 1.34× | 15 |
| Rhyme-SHAKE-512 | 0.92× | 15 |
| Rhyme-SM3-128 | 1.30× | 15 |
| Rhyme-SM3-256 | 1.90× | 15 |
| Rhyme-SM3-384 | 2.75× | 15 |
| Rhyme-SM3-512 | 1.63× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
