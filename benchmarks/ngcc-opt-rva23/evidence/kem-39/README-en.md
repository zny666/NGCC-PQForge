# kem-39 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| WeaverKEM-128 | 2.41x | 15 |
| WeaverKEM-256 | 1.95x | 15 |
| WeaverKEM-512 | 2.47x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-39/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| WeaverKEM-128 | [auxfunc_WeaverKEM-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-39/auxfunc_WeaverKEM-128_rvv.c)<br>[drng_WeaverKEM-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-39/drng_WeaverKEM-128_rvv.c) |
| WeaverKEM-256 | [auxfunc_WeaverKEM-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-39/auxfunc_WeaverKEM-256_rvv.c)<br>[drng_WeaverKEM-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-39/drng_WeaverKEM-256_rvv.c) |
| WeaverKEM-512 | [auxfunc_WeaverKEM-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-39/auxfunc_WeaverKEM-512_rvv.c)<br>[drng_WeaverKEM-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-39/drng_WeaverKEM-512_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| WeaverKEM-128 | 2.41× | 15 |
| WeaverKEM-256 | 1.95× | 15 |
| WeaverKEM-512 | 2.47× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
