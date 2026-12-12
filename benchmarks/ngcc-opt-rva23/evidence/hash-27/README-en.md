# hash-27 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Vedak-1024 | 5.68x | 90 |
| Vedak-512 | 5.67x | 90 |
| Vedak-768 | 5.89x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-27/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Vedak-512<br>Vedak-768<br>Vedak-1024 | [vedak_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-27/vedak_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Vedak-1024 | 5.68× | 90 |
| Vedak-512 | 5.67× | 90 |
| Vedak-768 | 5.89× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
