# sign-31 aarch64 adopted implementation

[中文](README.md)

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
