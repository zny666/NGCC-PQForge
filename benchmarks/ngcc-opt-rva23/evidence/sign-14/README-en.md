# sign-14 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lynxer-160f | 2.68x | 15 |
| Lynxer-160s | 2.72x | 15 |
| Lynxer-256f | 3.06x | 15 |
| Lynxer-256s | 2.84x | 3 |
| Lynxer-384f | 3.26x | 15 |
| Lynxer-384s | 3.00x | 3 |
| Lynxer-512f | 3.79x | 15 |
| Lynxer-512s | 2.55x | 3 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-14/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Lynxer-160f/160s/256f/384f/512f | [fields_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-14/fields_rvv.c) · [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-14/auxfunc_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lynxer-512f | 3.79× | 15 |
| Lynxer-384f | 3.26× | 15 |
| Lynxer-256f | 3.06× | 15 |
| Lynxer-160s | 2.72× | 15 |
| Lynxer-160f | 2.67× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
