# kem-36 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-36/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| TRIKE-2 | [decoder_planes_2.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_2.c)<br>[gf2x_rvv_2.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_2.c) |
| TRIKE-5 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_5.c) |
| TRIKE-7 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_7.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_7.c) |
| TRIKE-9 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_9.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_9.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| TRIKE-2 | 15.29× | 90 |
| TRIKE-5 | 15.92× | 90 |
| TRIKE-7 | 18.67× | 90 |
| TRIKE-9 | 21.22× | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
