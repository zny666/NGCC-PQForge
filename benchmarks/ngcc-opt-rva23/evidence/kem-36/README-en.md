# kem-36 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TRIKE-2 | 15.29x | 90 |
| TRIKE-5 | 15.92x | 90 |
| TRIKE-7 | 18.67x | 90 |
| TRIKE-9 | 21.22x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-36/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| TRIKE-2 | [decoder_planes_2.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_2.c)<br>[gf2x_rvv_2.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_2.c) |
| TRIKE-5 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_5.c) |
| TRIKE-7 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_7.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_7.c) |
| TRIKE-9 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_9.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_9.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TRIKE-2 | 15.29× | 90 |
| TRIKE-5 | 15.92× | 90 |
| TRIKE-7 | 18.67× | 90 |
| TRIKE-9 | 21.22× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
