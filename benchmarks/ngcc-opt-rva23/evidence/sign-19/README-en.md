# sign-19 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-19/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Phoenix-SM3-128f | [sm3drng_Phoenix-SM3-128f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-128f.c) |
| Phoenix-SM3-128s | [sm3drng_Phoenix-SM3-128s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-128s.c) |
| Phoenix-SM3-192f | [sm3drng_Phoenix-SM3-192f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-192f.c) |
| Phoenix-SM3-192s | [sm3drng_Phoenix-SM3-192s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-192s.c) |
| Phoenix-SM3-256f | [sm3drng_Phoenix-SM3-256f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-256f.c) |
| Phoenix-SM3-256s | [sm3drng_Phoenix-SM3-256s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-256s.c) |
| Phoenix-SM3-384f | [sm3drng_Phoenix-SM3-384f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-384f.c) |
| Phoenix-SM3-384s | [sm3drng_Phoenix-SM3-384s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-384s.c) |
| Phoenix-SM3-512f | [sm3drng_Phoenix-SM3-512f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-512f.c) |
| Phoenix-SM3-512s | [sm3drng_Phoenix-SM3-512s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-512s.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Phoenix-SM3-128f | 3.13× | 15 |
| Phoenix-SM3-128s | 3.12× | 15 |
| Phoenix-SM3-192f | 3.73× | 15 |
| Phoenix-SM3-192s | 3.70× | 15 |
| Phoenix-SM3-256f | 3.32× | 15 |
| Phoenix-SM3-256s | 3.26× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
