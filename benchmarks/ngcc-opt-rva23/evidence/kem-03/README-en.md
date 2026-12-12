# kem-03 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BAG-Loong-128 | 3.66x | 15 |
| BAG-Loong-256 | 3.10x | 15 |
| BAG-Loong-384 | 3.39x | 15 |
| BAG-Loong-512 | 3.34x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-03/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| BAG-Loong-128 | [auxfunc_BAG-Loong-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-128_rvv.c)<br>[drng_BAG-Loong-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-128_rvv.c) |
| BAG-Loong-256 | [auxfunc_BAG-Loong-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-256_rvv.c)<br>[drng_BAG-Loong-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-256_rvv.c) |
| BAG-Loong-384 | [auxfunc_BAG-Loong-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-384_rvv.c)<br>[drng_BAG-Loong-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-384_rvv.c) |
| BAG-Loong-512 | [auxfunc_BAG-Loong-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-512_rvv.c)<br>[drng_BAG-Loong-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BAG-Loong-128 | 3.66× | 15 |
| BAG-Loong-256 | 3.10× | 15 |
| BAG-Loong-384 | 3.39× | 15 |
| BAG-Loong-512 | 3.34× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
