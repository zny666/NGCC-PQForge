# sign-04 aarch64 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CEDRUSALPHA-160f | 1.80x | 90 |
| CEDRUSALPHA-160s | 1.81x | 90 |
| CEDRUSALPHA-256f | 1.64x | 90 |
| CEDRUSALPHA-256s | 1.72x | 90 |
| CEDRUSALPHA-384f | 2.67x | 90 |
| CEDRUSALPHA-384s | 2.55x | 90 |
| CEDRUSALPHA-512f | 3.05x | 90 |
| CEDRUSALPHA-512s | 3.10x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-04/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| CEDRUSALPHA-160f | [glue/CEDRUSALPHA-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160f/auxfunc.c)<br>[glue/CEDRUSALPHA-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160f/drng.c)<br>[private/160f/alpha160_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/160f/alpha160_batch.c) |
| CEDRUSALPHA-160s | [glue/CEDRUSALPHA-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160s/auxfunc.c)<br>[glue/CEDRUSALPHA-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160s/drng.c)<br>[private/160s/alpha160s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/160s/alpha160s_batch.c) |
| CEDRUSALPHA-256f | [glue/CEDRUSALPHA-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256f/auxfunc.c)<br>[glue/CEDRUSALPHA-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256f/drng.c)<br>[private/256f/alpha256f_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/256f/alpha256f_batch.c) |
| CEDRUSALPHA-256s | [glue/CEDRUSALPHA-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256s/auxfunc.c)<br>[glue/CEDRUSALPHA-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256s/drng.c)<br>[private/256s/alpha256s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/256s/alpha256s_batch.c) |
| CEDRUSALPHA-384f | [glue/CEDRUSALPHA-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384f/auxfunc.c)<br>[glue/CEDRUSALPHA-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384f/drng.c)<br>[private/384f/alpha384f_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/384f/alpha384f_batch.c) |
| CEDRUSALPHA-384s | [glue/CEDRUSALPHA-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384s/auxfunc.c)<br>[glue/CEDRUSALPHA-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384s/drng.c)<br>[private/384s/alpha384s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/384s/alpha384s_batch.c) |
| CEDRUSALPHA-512f | [glue/CEDRUSALPHA-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512f/auxfunc.c)<br>[glue/CEDRUSALPHA-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512f/drng.c)<br>[private/512f/alpha512f_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/512f/alpha512f_batch.c) |
| CEDRUSALPHA-512s | [glue/CEDRUSALPHA-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512s/auxfunc.c)<br>[glue/CEDRUSALPHA-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512s/drng.c)<br>[glue/alpha-batch-private/module_guard.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/alpha-batch-private/module_guard.c)<br>[private/512s/alpha512s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/512s/alpha512s_batch.c) |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
