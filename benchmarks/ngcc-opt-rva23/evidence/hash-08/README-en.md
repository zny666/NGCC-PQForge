# hash-08 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Duet-1024 | 4.74x | 15 |
| Duet-512 | 3.64x | 15 |
| Duet-768 | 4.64x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-08/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Duet-512 | [duet_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-08/duet_512_rvv.c) |
| Duet-768 | [duet_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-08/duet_768_rvv.c) |
| Duet-1024 | [duet_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-08/duet_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Duet-512 | 3.64× | 15 |
| Duet-768 | 4.64× | 15 |
| Duet-1024 | 4.74× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
