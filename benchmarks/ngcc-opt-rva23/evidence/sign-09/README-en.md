# sign-09 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| dove_classic_128 | 2.70x | 15 |
| dove_classic_256 | 5.15x | 15 |
| dove_classic_512 | 6.11x | 15 |
| dove_pkc_skc_128 | 2.78x | 15 |
| dove_pkc_skc_256 | 5.20x | 15 |
| dove_pkc_skc_512 | 6.13x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-09/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| dove_classic_128<br>dove_classic_256<br>dove_classic_512<br>dove_pkc_skc_128<br>dove_pkc_skc_256<br>dove_pkc_skc_512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/auxfunc_rvv.c)<br>[blas_matrix_ref_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/blas_matrix_ref_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/drng_rvv.c)<br>[gf256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/gf256_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| dove_classic_128 | 2.71x | 15 |
| dove_classic_256 | 5.15x | 15 |
| dove_classic_512 | 6.10x | 15 |
| dove_pkc_skc_128 | 2.77x | 15 |
| dove_pkc_skc_256 | 5.19x | 15 |
| dove_pkc_skc_512 | 6.13x | 15 |
Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Coverage extension

This round measures and publishes `dove_classic_512` and `dove_pkc_skc_512`, which the config had long declared but never published (+2 modules). They gain the most: **6.10x / 6.13x, both `target`**; full KAT passes 6/6. All six DOVE parameters are now published, end-to-end 2.71-6.13x.
