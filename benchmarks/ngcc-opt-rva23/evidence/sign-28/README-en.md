# sign-28 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| sydo_160f | 1.57x | 15 |
| sydo_160s | 1.21x | 15 |
| sydo_256f | 1.53x | 15 |
| sydo_256s | 1.19x | 15 |
| sydo_512f | 0.99x | 15 |
| sydo_512s | 1.02x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-28/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| sydo_160f | [aes_sydo_160f.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_160f.c) |
| sydo_160s | [aes_sydo_160s.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_160s.c) |
| sydo_256f | [aes_sydo_256f.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_256f.c) |
| sydo_256s | [aes_sydo_256s.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_256s.c) |
| sydo_512f | [aes_sydo_512f.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_512f.c) |
| sydo_512s | [aes_sydo_512s.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_512s.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| sydo_160f | 1.57× | 15 |
| sydo_160s | 1.21× | 15 |
| sydo_256f | 1.53× | 15 |
| sydo_256s | 1.19× | 15 |
| sydo_512f | 0.99× | 15 |
| sydo_512s | 1.02× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
