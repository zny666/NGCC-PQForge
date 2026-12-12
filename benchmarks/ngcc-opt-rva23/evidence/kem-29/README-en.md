# kem-29 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| PolarKEM-128 | 3.77x | 15 |
| PolarKEM-256 | 3.48x | 15 |
| PolarKEM-512 | 3.63x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-29/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| PolarKEM-128<br>PolarKEM-256<br>PolarKEM-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-29/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-29/drng_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| PolarKEM-128 | 3.77× | 15 |
| PolarKEM-512 | 3.63× | 15 |
| PolarKEM-256 | 3.48× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
