# hash-18 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MEGASCON-1024 | 2.95x | 15 |
| MEGASCON-384 | 3.19x | 15 |
| MEGASCON-384-XOF-1024 | 2.83x | 15 |
| MEGASCON-384-XOF-2048 | 2.77x | 15 |
| MEGASCON-384-XOF-256 | 3.04x | 15 |
| MEGASCON-512 | 3.20x | 15 |
| MEGASCON-512-XOF-1024 | 2.85x | 15 |
| MEGASCON-512-XOF-2048 | 2.79x | 15 |
| MEGASCON-512-XOF-256 | 3.09x | 15 |
| MEGASCON-768 | 2.93x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-18/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| MEGASCON-384 | [megascon_384_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_rvv.c) |
| MEGASCON-512 | [megascon_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_rvv.c) |
| MEGASCON-768 | [megascon_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_768_rvv.c) |
| MEGASCON-1024 | [megascon_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_1024_rvv.c) |
| MEGASCON-384-XOF-256<br>MEGASCON-384-XOF-1024<br>MEGASCON-384-XOF-2048 | [megascon_384_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_xof_rvv.c) |
| MEGASCON-512-XOF-256<br>MEGASCON-512-XOF-1024<br>MEGASCON-512-XOF-2048 | [megascon_512_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_xof_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MEGASCON-1024 | 2.95x | 15 |
| MEGASCON-384 | 3.19x | 15 |
| MEGASCON-384-XOF-1024 | 2.83x | 15 |
| MEGASCON-384-XOF-2048 | 2.77x | 15 |
| MEGASCON-384-XOF-256 | 3.04x | 15 |
| MEGASCON-512 | 3.20x | 15 |
| MEGASCON-512-XOF-1024 | 2.85x | 15 |
| MEGASCON-512-XOF-2048 | 2.79x | 15 |
| MEGASCON-512-XOF-256 | 3.09x | 15 |
| MEGASCON-768 | 2.93x | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.


## Coverage extension: the six XOF parameters

Previously only MEGASCON-384/512/768/1024 were covered. The two XOF source
directories (`MEGASCON-384-XOF`, `MEGASCON-512-XOF`) each build three output
lengths (256/1024/2048), giving 6 modules.

The transformation is identical to the covered parameters and has only two
parts: declare `pqf_megascon_chichi`/`pqf_megascon_rowmix`, and replace the three
scalar calls `chichi_scalar`/`bitperm_scalar`/`row_mix_scalar` inside
`permute2048_scalar` with those two asm kernels. The XOF files' first
substantive code difference from the matching plain parameter is at line 137
(after the permutation), so applying the same transformation directly to the
XOF source leaves the absorb/squeeze tail verbatim:
[megascon_384_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_xof_rvv.c),
[megascon_512_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_xof_rvv.c).

All 6 XOF KATs pass and all reach `pass` (2.77-3.09x); with the 4 plain parameters that is 10/10 `pass` (2.77-3.20x). An earlier revision recorded the two XOF-1024 at 2.47x (`below_target`); the numbers here are synced to the authoritative [CSV](../../comparison.csv).
