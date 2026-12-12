# kem-15 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| FLIT128_REF | 1.82x | 15 |
| FLIT256_REF | 1.50x | 15 |
| FLIT512_REF | 1.40x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-15/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| FLIT128_REF | [auxfunc_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/auxfunc_FLIT128_REF_rvv.c)<br>[decode_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/decode_FLIT128_REF_rvv.c)<br>[drng_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/drng_FLIT128_REF_rvv.c)<br>[ntt_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/ntt_FLIT128_REF_rvv.c) |
| FLIT256_REF | [auxfunc_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/auxfunc_FLIT256_REF_rvv.c)<br>[decode_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/decode_FLIT256_REF_rvv.c)<br>[drng_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/drng_FLIT256_REF_rvv.c)<br>[ntt_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/ntt_FLIT256_REF_rvv.c) |
| FLIT512_REF | [auxfunc_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/auxfunc_FLIT512_REF_rvv.c)<br>[decode_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/decode_FLIT512_REF_rvv.c)<br>[drng_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/drng_FLIT512_REF_rvv.c)<br>[ntt_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/ntt_FLIT512_REF_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| FLIT128_REF | 1.82× | 15 |
| FLIT256_REF | 1.50× | 15 |
| FLIT512_REF | 1.40× | 15 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
