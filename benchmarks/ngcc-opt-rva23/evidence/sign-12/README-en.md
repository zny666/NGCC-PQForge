# sign-12 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Galas-160F | 3.97x | 15 |
| Galas-160S | 1.95x | 15 |
| Galas-256F | 5.13x | 15 |
| Galas-256S | 1.69x | 15 |
| Galas-384F | 5.81x | 15 |
| Galas-384S | 2.13x | 15 |
| Galas-512F | 6.85x | 15 |
| Galas-512S | 2.50x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-12/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Galas-160F<br>Galas-160S<br>Galas-256F<br>Galas-256S<br>Galas-384F<br>Galas-384S<br>Galas-512F<br>Galas-512S | [gf2n_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-12/gf2n_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Galas-160F | 3.97× | 15 |
| Galas-160S | 1.95× | 15 |
| Galas-256F | 5.13× | 15 |
| Galas-256S | 1.69× | 15 |
| Galas-384F | 5.81× | 15 |
| Galas-384S | 2.13× | 15 |
| Galas-512F | 6.85× | 15 |
| Galas-512S | 2.50× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
