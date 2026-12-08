# kem-19 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-19/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Lore-SHAKE-L1 | [auxfunc_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L1_rvv.c)<br>[drng_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L1_rvv.c) |
| Lore-SHAKE-L2 | [auxfunc_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L2_rvv.c)<br>[drng_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L2_rvv.c) |
| Lore-SHAKE-L3 | [auxfunc_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L3_rvv.c)<br>[drng_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L3_rvv.c) |
| Lore-SHAKE-L4 | [auxfunc_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L4_rvv.c)<br>[drng_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L4_rvv.c) |
| Lore-SM3-L1 | [auxfunc_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L1_rvv.c)<br>[drng_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L1_rvv.c) |
| Lore-SM3-L2 | [auxfunc_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L2_rvv.c)<br>[drng_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L2_rvv.c) |
| Lore-SM3-L3 | [auxfunc_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L3_rvv.c)<br>[drng_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L3_rvv.c) |
| Lore-SM3-L4 | [auxfunc_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L4_rvv.c)<br>[drng_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L4_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 1.02× | 15 |
| Lore-SHAKE-L2 | 1.00× | 15 |
| Lore-SHAKE-L3 | 1.00× | 15 |
| Lore-SHAKE-L4 | 1.00× | 15 |
| Lore-SM3-L1 | 2.03× | 15 |
| Lore-SM3-L2 | 1.43× | 15 |
| Lore-SM3-L3 | 1.35× | 15 |
| Lore-SM3-L4 | 1.33× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
