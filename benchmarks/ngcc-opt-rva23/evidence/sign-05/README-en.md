# sign-05 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-05/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

The documented KATs and performance measurements cover correctness and elapsed time. These notes do not provide timing side-channel validation records for the target processor.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| sm4th_d3_128f_loose | [fields_sm4th_d3_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_loose.c) |
| sm4th_d3_128f_tight | [fields_sm4th_d3_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_tight.c) |
| sm4th_d3_128s_loose | [fields_sm4th_d3_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_loose.c) |
| sm4th_d3_128s_tight | [fields_sm4th_d3_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_tight.c) |
| sm4th_em_d2_128f_loose | [fields_sm4th_em_d2_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_loose.c) |
| sm4th_em_d2_128f_tight | [fields_sm4th_em_d2_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_tight.c) |
| sm4th_em_d2_128s_loose | [fields_sm4th_em_d2_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_loose.c) |
| sm4th_em_d2_128s_tight | [fields_sm4th_em_d2_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_tight.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| sm4th_d3_128f_loose | 2.13× | 15 |
| sm4th_d3_128f_tight | 1.00× | 15 |
| sm4th_d3_128s_loose | 2.19× | 15 |
| sm4th_d3_128s_tight | 1.00× | 15 |
| sm4th_em_d2_128f_loose | 2.20× | 15 |
| sm4th_em_d2_128f_tight | 1.00× | 15 |
| sm4th_em_d2_128s_loose | 2.21× | 15 |
| sm4th_em_d2_128s_tight | 0.95× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
