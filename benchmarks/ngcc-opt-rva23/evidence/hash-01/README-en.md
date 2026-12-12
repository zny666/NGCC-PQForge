# hash-01 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| AFS-TrEDM-1024 | 4.47x | 15 |
| AFS-TrEDM-512 | 4.26x | 15 |
| AFS-TrEDM-768 | 4.38x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-01/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| AFS-TrEDM-512<br>AFS-TrEDM-768<br>AFS-TrEDM-1024 | [afs_lmds1600_s6_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-01/afs_lmds1600_s6_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| AFS-TrEDM-512 | 4.26× | 15 |
| AFS-TrEDM-768 | 4.38× | 15 |
| AFS-TrEDM-1024 | 4.47× | 15 |

GF(32) Cauchy MDS (mds_col, 78% hotspot) converted to a fixed XOR network (25 outputs, 213 register-resident XORs), eliminating the generic gf32_mul_const loop/branch/xtime. aarch64-inspired. Source-specific notes in the paired Chinese document.
