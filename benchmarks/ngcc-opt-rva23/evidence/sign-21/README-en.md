# sign-21 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-21/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| ReSolveD-alpha-160f | [enc_ReSolveD-alpha-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160f_rvv.c) |
| ReSolveD-alpha-160s | [enc_ReSolveD-alpha-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160s_rvv.c) |
| ReSolveD-alpha-256f | [enc_ReSolveD-alpha-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256f_rvv.c) |
| ReSolveD-alpha-256s | [enc_ReSolveD-alpha-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256s_rvv.c) |
| ReSolveD-alpha-384f<br>ReSolveD-alpha-384s<br>ReSolveD-alpha-512f<br>ReSolveD-alpha-512s | enc 替换（AES 函数），但 PRG 走 Rijndael-256/SHACAL2，1.0× below_target |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 6.85× | 15 |
| ReSolveD-alpha-160s | 16.95× | 15 |
| ReSolveD-alpha-256f | 12.47× | 15 |
| ReSolveD-alpha-256s | 24.57× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
