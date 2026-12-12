# sign-31 aarch64 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TSUOV_128 | 1.09x | 90 |
| TSUOV_256 | 0.61x | 9 |
| TSUOV_512 | 0.92x | 9 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-31/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| TSUOV_128 | [glue/TSUOV_128/tsuov_core.c](../../../../vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_128/tsuov_core.c) |
| TSUOV_256 | [glue/TSUOV_256/tsuov_core.c](../../../../vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_256/tsuov_core.c)、同目录 `auxfunc.c`、`drng.c` |
| TSUOV_512 | [glue/TSUOV_512/tsuov_core.c](../../../../vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_512/tsuov_core.c)、同目录 `auxfunc.c`、`drng.c` |
| Parameter | End-to-end mean speedup | Median speedup | Samples per side数 |
| --- | ---: | ---: | ---: |
| TSUOV_256 | 1.199× | 1.147× | 9 |
| TSUOV_512 | 1.261× | 1.228× | 9 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
