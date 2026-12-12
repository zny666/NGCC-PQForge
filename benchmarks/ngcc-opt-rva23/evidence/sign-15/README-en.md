# sign-15 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| lwrdsa128 | 1.96x | 15 |
| lwrdsa192 | 2.74x | 15 |
| lwrdsa256 | 1.41x | 15 |
| lwrdsa512 | 1.89x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-15/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| lwrdsa128 | [auxfunc_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa128_rvv.c)<br>[drng_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa128_rvv.c) |
| lwrdsa192 | [auxfunc_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa192_rvv.c)<br>[drng_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa192_rvv.c) |
| lwrdsa256 | [auxfunc_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa256_rvv.c)<br>[drng_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa256_rvv.c) |
| lwrdsa512 | [auxfunc_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa512_rvv.c)<br>[drng_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| lwrdsa128 | 1.96x | 15 |
| lwrdsa192 | 2.74x | 15 |
| lwrdsa256 | 1.41x | 15 |
| lwrdsa512 | 1.89x | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## lwrdsa512: RVV for the three-level Toom-Cook

lwrdsa512 previously only wired SM3 (`auxfunc.c`/`drng.c`); `poly.c` was not
replaced. perf on the adopted build put **75.6% of runtime in
`schoolbook_8`/`toom4_32`/`toom4_128`/`pol_mul`** - the entire remaining hot spot
is multiplication.

The reference is three nested Toom-Cook-4 levels (512->128->32->8) with a scalar
uint64 8x8 schoolbook base case. Every step of its evaluation and interpolation
is a uint64 add/sub/mul/shift, so the vectorization is **mechanical**: e64 lanes
reproduce the reference's mod-2^64 wraparound exactly, including the mod-2^32
odd inverses (2863311531, 954437177, 4008636143) and the `>>3`/`>>1`/`>>2` steps.
**No algebra is re-derived.** The three levels collapse into one generic layer
parameterized by slice length and sub-product routine
([gen_poly512.py](../../../../vendor/ngcc-opt-rva23/sign-15/gen_poly512.py)
generates [poly_lwrdsa512.c](../../../../vendor/ngcc-opt-rva23/sign-15/poly_lwrdsa512.c));
everything after `pol_mul` is kept byte-for-byte.

Evaluation uses e64m4 (16 lanes), interpolation e64m2 (8 lanes: seven r
registers plus one temporary), and the 8x8 base case keeps b resident in one
e64m2 vector.

**Control experiment**: gcc -O2 already auto-vectorizes the reference's
`toom4_32` (78 vector instructions in the disassembly) but not `schoolbook_8`
(0). A variant replacing only `schoolbook_8` and keeping the reference Toom
layers measures 1.663x, **below** the full replacement's 1.89x, so the full
version is adopted.

Differential: [tests/verify_mul512.c](../../../../tests/rva23/sign-15/verify_mul512.c)
+ [tests/run_verify512.sh](../../../../vendor/ngcc-opt-rva23/sign-15/tests/run_verify512.sh),
1200 cases (400 random sets including negative coefficients, all-zero, all-Q-1,
all-one, plus c aliasing a and c aliasing b), all `ALL OK`. Full KAT 4/4 pass.

lwrdsa512 improves from 1.55x to **1.89x**, still
`below_target`: after hardware SM3 the remaining time is spread across
sampling, encoding and multiplication.
