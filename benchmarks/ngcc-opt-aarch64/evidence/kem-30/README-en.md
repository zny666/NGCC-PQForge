# PolarLAC (kem-30) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| POLARLAC-128 | 1.83x | 90 |
| POLARLAC-256 | 1.99x | 90 |
| POLARLAC-512 | 2.82x | 90 |
| POLARLAC-512-Star | 2.55x | 90 |
| POLARLAC-Light | 1.72x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-30/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Each parameter set integrates NEON forward/inverse NTTs and quadratic, quartic, or eight-coefficient base multiplication. The 256 set uses four-coefficient multiplication; 512/512-Star uses vector pointwise multiplication and Polar min-sum computation. Auxiliary SM3 inputs and outputs are transposed across four lanes.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/whole.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/whole.S), [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| POLARLAC-Light | [glue/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/auxfunc_neon.c)<br>[glue/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/drng_neon.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/ntt.c) |
| POLARLAC-128 | [glue/POLARLAC-128/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-128/auxfunc_neon.c)<br>[glue/POLARLAC-128/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-128/drng_neon.c)<br>[glue/POLARLAC-128/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-128/ntt.c) |
| POLARLAC-256 | [asm/polarlac-256-whole.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/polarlac-256-whole.S)<br>[glue/POLARLAC-256/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256/auxfunc_neon.c)<br>[glue/POLARLAC-256/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256/drng_neon.c)<br>[glue/POLARLAC-256/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256/ntt.c) |
| POLARLAC-512 | [asm/polarlac_ternary.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/polarlac_ternary.S)<br>[glue/POLARLAC-512/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/auxfunc_neon.c)<br>[glue/POLARLAC-512/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/drng_neon.c)<br>[glue/POLARLAC-512/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/ntt.c)<br>[glue/POLARLAC-512/polar.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/polar.c)<br>[glue/POLARLAC-512/poly_blocks.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/poly_blocks.c)<br>[glue/POLARLAC-512/sample.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/sample.c) |
| POLARLAC-512-Star | [asm/polarlac_star_ternary.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/polarlac_star_ternary.S)<br>[glue/POLARLAC-512-Star/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/auxfunc_neon.c)<br>[glue/POLARLAC-512-Star/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/drng_neon.c)<br>[glue/POLARLAC-512-Star/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/ntt.c)<br>[glue/POLARLAC-512-Star/polar.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/polar.c)<br>[glue/POLARLAC-512-Star/poly_crt_blocks.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/poly_crt_blocks.c)<br>[glue/POLARLAC-512-Star/sample.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/sample.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| POLARLAC-128 | 90 | -2.248% | 0.465% | Component Gains |
| POLARLAC-256 | 90 | 0.117% | 0.674% | Component Gains |
| POLARLAC-512 | 90 | 1.858% | 1.908% | Paired Measurements |
| POLARLAC-512-Star | 90 | -1.256% | -2.717% | Component Gains |
| POLARLAC-Light | 90 | 0.975% | 1.469% | Component Gains |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| POLARLAC-128 | `con_poly_mul_ntt` | 21.727% |
| POLARLAC-128 | `mq_poly_pointwise_mul` | 14.040% |
| POLARLAC-256 | `pseudoXOF` | 3.160% |
| POLARLAC-512 | `decode_polar` | 14.707% |
| POLARLAC-512-Star | `poly_compress` | 42.570% |
| POLARLAC-512-Star | `poly_decompress` | 33.425% |
| POLARLAC-Light | `pseudoXOF` | 4.074% |

Generated outputs from the current reference and adopted implementations, API/RNG checks, component models, page-boundary checks, ABI checks, standalone builds, and main-tree dependency checks passed. The existing mismatch with the author-provided KAT in the reference implementation remains; the author KAT command returns 2. Measurements used 90 samples per side, with 30 seed groups repeated over three rounds and 64 warmup calls per side.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/polarlac-deep-quadratic-r266`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
