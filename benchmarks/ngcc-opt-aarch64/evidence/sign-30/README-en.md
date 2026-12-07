# TRINE (sign-30) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-30/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Inner loops of modular matrix computation are unrolled into NEON four-lane reduction and grouped dot products/linear combinations. Canonicality checks are fused with computation, staging results before falling back to the original scalar path for noncanonical inputs or unsupported layouts.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-30/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| TRINE-128-Balanced | [glue/TRINE-128-Balanced/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-Balanced/auxfunc.c)<br>[glue/TRINE-128-Balanced/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-Balanced/drng.c)<br>[glue/TRINE-128-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-Balanced/matrixmod_expanded.c) |
| TRINE-256-Balanced | [glue/TRINE-256-Balanced/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/auxfunc.c)<br>[glue/TRINE-256-Balanced/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/drng.c)<br>[glue/TRINE-256-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/matrixmod_expanded.c) |
| TRINE-512-Balanced | [glue/TRINE-512-Balanced/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-Balanced/auxfunc.c)<br>[glue/TRINE-512-Balanced/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-Balanced/drng.c)<br>[glue/TRINE-512-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-Balanced/matrixmod_expanded.c) |
| TRINE-128-ShortSig | [glue/TRINE-128-ShortSig/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-ShortSig/auxfunc.c)<br>[glue/TRINE-128-ShortSig/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-ShortSig/drng.c)<br>[glue/TRINE-128-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-ShortSig/matrixmod_expanded.c) |
| TRINE-256-ShortSig | [glue/TRINE-256-ShortSig/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/auxfunc.c)<br>[glue/TRINE-256-ShortSig/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/drng.c)<br>[glue/TRINE-256-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/matrixmod_expanded.c) |
| TRINE-512-ShortSig | [glue/TRINE-512-ShortSig/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-ShortSig/auxfunc.c)<br>[glue/TRINE-512-ShortSig/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-ShortSig/drng.c)<br>[glue/TRINE-512-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-ShortSig/matrixmod_expanded.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| TRINE-128-Balanced | 9 | 19.911% | 20.022% | Paired Measurements |
| TRINE-128-ShortSig | 9 | 20.069% | 20.086% | Paired Measurements |
| TRINE-256-Balanced | 9 | -0.335% | -0.600% | Component Gains |
| TRINE-256-ShortSig | 9 | -0.762% | -0.379% | Component Gains |
| TRINE-512-Balanced | 6 | 34.929% | 34.888% | Paired Measurements |
| TRINE-512-ShortSig | 9 | 34.709% | 34.733% | Paired Measurements |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| TRINE-128-Balanced | `pqf_trine_combination_component` | 29.704% |
| TRINE-128-Balanced | `pqf_trine_diag_component` | -22.752% |
| TRINE-128-Balanced | `pqf_trine_mul_component` | 54.881% |
| TRINE-128-Balanced | `pqf_trine_rect_component` | 82.284% |
| TRINE-128-Balanced | `pqf_trine_transpose_component` | 11.218% |
| TRINE-128-Balanced | `pqf_trine_vec_component` | -1.945% |
| TRINE-128-ShortSig | `pqf_trine_combination_component` | 29.865% |
| TRINE-128-ShortSig | `pqf_trine_diag_component` | -24.216% |
| TRINE-128-ShortSig | `pqf_trine_mul_component` | 54.702% |
| TRINE-128-ShortSig | `pqf_trine_rect_component` | 82.216% |
| TRINE-128-ShortSig | `pqf_trine_transpose_component` | 15.035% |
| TRINE-128-ShortSig | `pqf_trine_vec_component` | 0.615% |
| TRINE-256-Balanced | `pqf_trine_combination_component` | 2.284% |
| TRINE-256-Balanced | `pqf_trine_diag_component` | -40.521% |
| TRINE-256-Balanced | `pqf_trine_mul_component` | -0.258% |
| TRINE-256-Balanced | `pqf_trine_rect_component` | 80.697% |
| TRINE-256-Balanced | `pqf_trine_transpose_component` | 0.740% |
| TRINE-256-Balanced | `pqf_trine_vec_component` | -1.772% |
| TRINE-256-ShortSig | `pqf_trine_combination_component` | -3.010% |
| TRINE-256-ShortSig | `pqf_trine_diag_component` | -41.621% |
| TRINE-256-ShortSig | `pqf_trine_mul_component` | 0.083% |
| TRINE-256-ShortSig | `pqf_trine_rect_component` | 80.847% |
| TRINE-256-ShortSig | `pqf_trine_transpose_component` | 0.373% |
| TRINE-256-ShortSig | `pqf_trine_vec_component` | -1.774% |
| TRINE-512-Balanced | `pqf_trine_combination_component` | 34.402% |
| TRINE-512-Balanced | `pqf_trine_diag_component` | -42.205% |
| TRINE-512-Balanced | `pqf_trine_mul_component` | 60.309% |
| TRINE-512-Balanced | `pqf_trine_rect_component` | 76.826% |
| TRINE-512-Balanced | `pqf_trine_transpose_component` | 13.241% |
| TRINE-512-Balanced | `pqf_trine_vec_component` | 8.643% |
| TRINE-512-ShortSig | `pqf_trine_combination_component` | 34.090% |
| TRINE-512-ShortSig | `pqf_trine_diag_component` | -38.394% |
| TRINE-512-ShortSig | `pqf_trine_mul_component` | 61.856% |
| TRINE-512-ShortSig | `pqf_trine_rect_component` | 77.361% |
| TRINE-512-ShortSig | `pqf_trine_transpose_component` | 12.801% |
| TRINE-512-ShortSig | `pqf_trine_vec_component` | 8.507% |

The final sources passed build and module-loading checks, and end-to-end performance collection for the candidate is complete. Additional API, ABI, KAT, and model validation stopped at the user's request; existing records retain their actual scope, and this adoption does not claim full functional validation. TRINE-512-Balanced used 6 samples per side; the others used 9 per side. The interrupted Balanced batch was excluded from the statistics.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/trine-deep-matrix-r272`
- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/trine-deep-matrix-r272/full-publication-evidence-08803cc0fb7b353716165060e6c33463c1c3ae5eb1ab083394c903a05c2af53e.json`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.


## Further optimization of the adopted implementation

Building on existing NEON matrix operations, canonical products and dot products of up to 81 terms use SQDMULH reciprocal multiplication and one masked subtraction. Inputs stay below 2³¹ and the quotient underestimates by at most one. Constant-time row operations use NEON scaling, masked addition and multiply-subtract. The variable-time RREF actually used for rank, inverse and left/right kernels uses the same row kernels, preserving pivot search, swap order and zero-factor branches. Noncanonical inputs retain the scalar semantics. Diagonal scaling also uses fewer reduction steps.

| Parameter | End-to-end mean speedup | Median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| TRINE-256-Balanced | 1.056× | 1.050× | 9 |
| TRINE-256-ShortSig | 1.050× | 1.090× | 9 |

Sources: [glue/TRINE-256-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/matrixmod_expanded.c) · [glue/TRINE-256-Balanced/matrixelim_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/matrixelim_neon.c) · [glue/TRINE-256-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/matrixmod_expanded.c) · [glue/TRINE-256-ShortSig/matrixelim_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/matrixelim_neon.c).

Adopted parameters passed 2,472 arithmetic comparisons and 3,576 ASan/UBSan guarded checks covering row-vector boundaries, zero pivots, singular/corank matrices, noncanonical inputs and kernel/inverse outputs. Reciprocal reduction additionally passed all canonical field products and every quotient boundary below 2³¹, totaling 18,863,620 vector-lane comparisons.

Ratios compare with the published AArch64 implementation at task start. Apple M4 Pro/macOS, one thread, no CPU pinning, three alternating-order batches per side, serial formal measurements and 56-byte messages. End-to-end sums the three API times in each sample. The final CSV directly contains the adopted µs data and cycles estimated at 4.5 GHz.

Full paired API comparisons passed 24 cases checking output bytes, lengths, statuses and DRNG; all 2 full parameter-specific KATs passed.

Complete evidence is retained at `/Users/bytedance/Library/Caches/pqforge-arm-optimization/qube-pike-trine`: `final/sign-30/<parameter>/receipt.json`, `optimized/sign-30/sign-30.build.json`, `baseline.json`, `api-diff.json` and `kat.json`. SHA-256 binds sources, modules, KAT artifacts and raw samples.
