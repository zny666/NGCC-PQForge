# kem-38 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| UVW-KEM-128 | 1.71x | 15 |
| UVW-KEM-256 | 1.65x | 3 |
| UVW-KEM-512 | 1.81x | 3 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-38/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| UVW-KEM-128 | [KEM_AlgorithmInstance_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/KEM_AlgorithmInstance_128.c) · [list_decoding_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/list_decoding_128.c) · [gf_math_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/gf_math_128.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| UVW-KEM-128 | 1.72× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
