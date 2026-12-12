# hash-33 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Thunder-1024 | 3.64x | 15 |
| Thunder-512 | 3.72x | 15 |
| Thunder-768 | 3.89x | 15 |
| Thunder-XOF-256 | 1.62x | 15 |
| Thunder-XOF-384 | 1.68x | 15 |
| Thunder-XOF-512 | 1.73x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-33/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Thunder-512 | [thunder_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_512_rvv.c) |
| Thunder-768 | [thunder_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_768_rvv.c) |
| Thunder-1024 | [thunder_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_1024_rvv.c) |
| Thunder-XOF-256<br>Thunder-XOF-384<br>Thunder-XOF-512 | [thunder_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_xof_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Thunder-1024 | 3.64x | 15 |
| Thunder-512 | 3.72x | 15 |
| Thunder-768 | 3.89x | 15 |
| Thunder-XOF-256 | 1.62x | 15 |
| Thunder-XOF-384 | 1.68x | 15 |
| Thunder-XOF-512 | 1.73x | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Coverage extension: the three XOF parameters

Previously only Thunder-512/768/1024 were covered. The three XOF instances
(Thunder-XOF-256/384/512) share **one identical**
`CryptHash_AlgorithmInstance.c`, and its permutation region matches the
Thunder-512 reference line for line apart from comments (the first substantive
code difference is at line 162, after `permutation` ends). So the verified
permutation region (`pi_step` constant-index unrolling plus the
`pqf_thunder_pho/theta/chi` asm kernels) is spliced onto the XOF's own
absorb/squeeze tail, giving
[thunder_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_xof_rvv.c)
- one file covering all three parameters. The XOF tail is preserved byte for byte.

The spliced file carries GBK/mojibake comment bytes from the reference, which
the build tool cannot read as UTF-8. After confirming that **no non-ASCII
character remains once comments are stripped**, the comments were normalized to
UTF-8; code bytes are unchanged.

All three XOF KATs pass; end-to-end 1.62-1.73x (`below_target`) because the XOF
squeeze loop dilutes the permutation's share. The three plain parameters remain
`pass` at 3.23-3.26x on the tool's median basis.

