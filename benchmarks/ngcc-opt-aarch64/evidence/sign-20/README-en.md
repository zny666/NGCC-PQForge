# Qing Luan (sign-20) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| QingLuan-128 | 1.51x | 90 |
| QingLuan-256 | 1.98x | 90 |
| QingLuan-384 | 2.30x | 90 |
| QingLuan-512 | 3.06x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-20/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Byte-sized prime-field dot products use NEON multiply-add and modular reduction. Hash/XOF for 256/384/512 uses vector transposition such as LD4 to organize four-lane SM3 inputs, states, and digests; 128 retains the existing hash_adapter.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-20/asm/sm3.S), [asm/fq_dot.S](../../../../vendor/ngcc-opt-aarch64/sign-20/asm/fq_dot.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| QingLuan-128 | [glue/QingLuan-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-128/auxfunc.c)<br>[glue/QingLuan-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-128/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_adapter.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_adapter.c) |
| QingLuan-256 | [glue/QingLuan-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-256/auxfunc.c)<br>[glue/QingLuan-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-256/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_transposed.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_transposed.c) |
| QingLuan-384 | [glue/QingLuan-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-384/auxfunc.c)<br>[glue/QingLuan-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-384/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_transposed.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_transposed.c) |
| QingLuan-512 | [glue/QingLuan-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-512/auxfunc.c)<br>[glue/QingLuan-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-512/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_transposed.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_transposed.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| QingLuan-128 | 90 | 0.264% | 0.573% | Existing Implementation Retained |
| QingLuan-256 | 90 | 2.795% | 2.529% | Paired Measurements |
| QingLuan-384 | 90 | 2.856% | 2.714% | Paired Measurements |
| QingLuan-512 | 90 | 3.541% | 3.606% | Paired Measurements |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| QingLuan-128 | `pqf_qing_component_hash` | -0.825% |
| QingLuan-128 | `pqf_qing_component_xof` | 1.404% |
| QingLuan-256 | `pqf_qing_component_hash` | 2.712% |
| QingLuan-256 | `pqf_qing_component_xof` | 1.670% |
| QingLuan-384 | `pqf_qing_component_hash` | 3.899% |
| QingLuan-384 | `pqf_qing_component_xof` | 4.567% |
| QingLuan-512 | `pqf_qing_component_hash` | 6.833% |
| QingLuan-512 | `pqf_qing_component_xof` | 1.648% |

The final sources passed build and module-loading checks, and end-to-end performance collection for the candidate is complete. Additional API, ABI, KAT, and model validation stopped at the user's request; existing records retain their actual scope, and this adoption does not claim full functional validation. Each parameter set used 90 samples per side in 3 batches of 30, with 1 warmup call per side per batch. Loading checks call only open/info/close.

QingLuan-128 retains the existing implementation, whose measurements are used in the final CSV. The paired changes in the table describe the proposed candidate; its components did not achieve a stable improvement.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/qing-deep-hash-r274`
- `<cache>/pqforge-arm-optimization/round2-resume/qing-deep-hash-r274/full-publication-evidence-cac8a166464ddb93b3cab487dd176d34cd7276c6f51045b39d805a637e754294.json`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
