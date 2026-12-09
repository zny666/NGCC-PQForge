# hash-07 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-07/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Dragon-512<br>Dragon-768<br>Dragon-1024 | [dragon_inline.c](../../../../vendor/ngcc-opt-rva23/hash-07/dragon_inline.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Dragon-512 | 4.19× | 15 |
| Dragon-768 | 4.06× | 15 |
| Dragon-1024 | 3.77× | 15 |

Update/phi marked always_inline so gcc register-resident unrolls the 16-round ARX (zbb ror), eliminating per-Update call/load/store overhead. aarch64-inspired scalar approach (RVV column vectorization gave only 1.29x). Source-specific notes in the paired Chinese document.
