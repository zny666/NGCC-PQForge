# hash-07 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Dragon-1024 | 4.78x | 15 |
| Dragon-512 | 5.04x | 15 |
| Dragon-768 | 5.39x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-07/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Dragon-512<br>Dragon-768<br>Dragon-1024 | [dragon_inline.c](../../../../vendor/ngcc-opt-rva23/hash-07/dragon_inline.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Dragon-512 | 5.04× | 15 |
| Dragon-768 | 5.39× | 15 |
| Dragon-1024 | 4.78× | 15 |

Update/phi marked always_inline so gcc register-resident unrolls the 16-round ARX (zbb ror), eliminating per-Update call/load/store overhead. aarch64-inspired scalar approach (RVV column vectorization gave only 1.29x). Source-specific notes in the paired Chinese document.
