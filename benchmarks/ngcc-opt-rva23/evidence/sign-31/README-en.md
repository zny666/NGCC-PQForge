# sign-31 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TSUOV_128 | 2.02x | 24 |
| TSUOV_256 | 2.24x | 24 |
| TSUOV_512 | 2.62x | 24 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-31/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| TSUOV_128<br>TSUOV_256<br>TSUOV_512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-31/auxfunc_rvv.c)<br>[tsuov_core_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-31/tsuov_core_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TSUOV_128 | 2.02× | 24 |
| TSUOV_256 | 2.24× | 24 |
| TSUOV_512 | 2.62× | 24 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
