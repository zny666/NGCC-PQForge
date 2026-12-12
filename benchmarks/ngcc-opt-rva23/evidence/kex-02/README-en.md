# kex-02 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| AFS_KEX_C128 | 1.75x | 30 |
| AFS_KEX_C256 | 2.12x | 30 |
| AFS_KEX_C512 | 2.41x | 30 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-02/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| AFS_KEX_C128<br>AFS_KEX_C256<br>AFS_KEX_C512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-02/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-02/drng_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| AFS_KEX_C512 | 2.40× | 30 |
| AFS_KEX_C256 | 2.12× | 30 |
| AFS_KEX_C128 | 1.75× | 30 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
