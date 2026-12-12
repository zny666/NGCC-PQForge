# sign-03 aarch64 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CEDRUSC-160f | 1.74x | 90 |
| CEDRUSC-160s | 1.64x | 90 |
| CEDRUSC-256f | 1.73x | 90 |
| CEDRUSC-256s | 1.62x | 90 |
| CEDRUSC-384f | 3.58x | 90 |
| CEDRUSC-384s | 2.48x | 90 |
| CEDRUSC-512f | 3.36x | 90 |
| CEDRUSC-512s | 2.90x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-03/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CEDRUSC-160f | [glue/CEDRUSC-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160f/auxfunc.c)<br>[glue/CEDRUSC-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160f/drng.c)<br>[private/160f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/160f/cedrusc_batch.c) |
| CEDRUSC-160s | [glue/CEDRUSC-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160s/auxfunc.c)<br>[glue/CEDRUSC-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160s/drng.c)<br>[private/160s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/160s/cedrusc_batch.c) |
| CEDRUSC-256f | [glue/CEDRUSC-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256f/auxfunc.c)<br>[glue/CEDRUSC-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256f/drng.c)<br>[private/256f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/256f/cedrusc_batch.c) |
| CEDRUSC-256s | [glue/CEDRUSC-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256s/auxfunc.c)<br>[glue/CEDRUSC-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256s/drng.c)<br>[private/256s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/256s/cedrusc_batch.c) |
| CEDRUSC-384f | [glue/CEDRUSC-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384f/auxfunc.c)<br>[glue/CEDRUSC-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384f/drng.c)<br>[private/384f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/384f/cedrusc_batch.c) |
| CEDRUSC-384s | [glue/CEDRUSC-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384s/auxfunc.c)<br>[glue/CEDRUSC-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384s/drng.c)<br>[private/384s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/384s/cedrusc_batch.c) |
| CEDRUSC-512f | [glue/CEDRUSC-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512f/auxfunc.c)<br>[glue/CEDRUSC-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512f/drng.c)<br>[private/512f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512f/cedrusc_batch.c) |
| CEDRUSC-512s | [glue/CEDRUSC-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512s/auxfunc.c)<br>[glue/CEDRUSC-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512s/drng.c)<br>[private/512s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512s/cedrusc_batch.c)<br>[private/512s/fors_candidate.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512s/fors_candidate.c)<br>[private/512s/xof_candidate.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512s/xof_candidate.c) |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
