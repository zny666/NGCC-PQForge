# sign-24 aarch64 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Sigurd-128 | 1.06x | 90 |
| Sigurd-256 | 1.14x | 90 |
| Sigurd-512 | 0.41x | 9 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-24/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Sigurd-128 | [glue/Sigurd-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-128/auxfunc.c)<br>[glue/Sigurd-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-128/drng.c) |
| Sigurd-256 | [glue/Sigurd-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-256/auxfunc.c)<br>[glue/Sigurd-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-256/drng.c) |
| Sigurd-512 | [glue/Sigurd-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/auxfunc.c)<br>[glue/Sigurd-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/drng.c)<br>[glue/Sigurd-512/sig_core.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/sig_core.c)<br>[glue/Sigurd-512/rsencode.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/rsencode.c) |
| Parameter | End-to-end mean speedup | Median speedup | Samples per side数 |
| --- | ---: | ---: | ---: |
| Sigurd-512 | 1.073× | 1.053× | 9 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
