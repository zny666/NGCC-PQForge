# kex-06 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-06/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| MAMBA-NIKE-128<br>MAMBA-NIKE-192<br>MAMBA-NIKE-256<br>MAMBA-NIKE-384<br>MAMBA-NIKE-512 | [poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-06/poly_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MAMBA-NIKE-128 | 2.13× | 15 |
| MAMBA-NIKE-192 | 2.96× | 15 |
| MAMBA-NIKE-256 | 2.90× | 15 |
| MAMBA-NIKE-384 | 2.23× | 15 |
| MAMBA-NIKE-512 | 2.31× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## ⚠ Published data is not reproducible (defect at HEAD, needs fixing)

**The committed overlay does not link**: `poly_rvv.c` declares and calls `pqf_nike_interp7`, but `asm/nike.S` defines only `pqf_nike_eval7`, `pqf_nike_conv64_acc`, `pqf_nike_conv64` and `pqf_nike_conv32` - **there is no definition of `pqf_nike_interp7` anywhere in the repository**. Building through the harness fails with `undefined reference to pqf_nike_interp7`.

The defect has existed since the introducing commit `0ba276643` (`git log -S` confirms the symbol was never defined), so the 4.5-7.3x in this directory's table and the five kex-06 rows in the CSV **cannot be reproduced from the currently committed source**.

Fixing it requires restoring the 7-point Toom-Cook interpolation kernel (evaluation points `inf, 2, 1, -1, 1/2, -1/2, 0`, with the `1/2` points scaled by 8), handling non-invertible divisions such as `/12` under mod 2^16 - `poly_rvv.c`'s comment explains it relies on the exactness argument for "one Toom level only, product modulo q = 2^13". Until it is restored and re-passes KAT and paired confirmation, **this candidate's data should not be treated as verified**.
