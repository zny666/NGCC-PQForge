# kem-05 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BIKE_v2_128 | 8.53x | 15 |
| BIKE_v2_256 | 17.69x | 15 |
| BIKE_v2_512 | 18.60x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-05/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| BIKE_v2_128<br>BIKE_v2_256<br>BIKE_v2_512 | [ntl_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-05/ntl_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BIKE_v2_128 | 8.53× | 15 |
| BIKE_v2_256 | 17.69× | 15 |
| BIKE_v2_512 | 18.60× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
