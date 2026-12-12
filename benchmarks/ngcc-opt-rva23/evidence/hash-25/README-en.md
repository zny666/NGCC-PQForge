# hash-25 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TaiChi-1024 | 3.17x | 15 |
| TaiChi-512 | 2.90x | 15 |
| TaiChi-768 | 3.24x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-25/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| TaiChi-512 | [taichi_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-25/taichi_512_rvv.c) |
| TaiChi-768 | [taichi_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-25/taichi_768_rvv.c) |
| TaiChi-1024 | [taichi_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-25/taichi_1024_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TaiChi-512 | 2.90× | 15 |
| TaiChi-768 | 3.24× | 15 |
| TaiChi-1024 | 3.17× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
