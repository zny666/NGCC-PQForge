# QIMEN-PIKE (kem-31) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NGCC-1 | 1.03x | 30 |
| NGCC-2 | 0.98x | 90 |
| NGCC-3 | 0.17x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-31/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Fp and Fp2 arithmetic is fused within the same compilation unit, directly inlining the underlying modmul/modsqr to reduce wrapper calls. Batched inversion in NGCC-2/3 first computes the norms a²+b², then uses prefix products and one inversion in Fp before reconstructing each Fp2 element in reverse order.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-31/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| NGCC-1 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/drng_asm.c)<br>[field_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_fused.c)<br>[fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/fp2_fused.c)<br>[pike_hash_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/pike_hash_asm.c) |
| NGCC-2 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/drng_asm.c)<br>[field_expanded_2.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_expanded_2.c)<br>[fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/fp2_fused.c) |
| NGCC-3 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/drng_asm.c)<br>[field_expanded_3.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_expanded_3.c)<br>[fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/fp2_fused.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| NGCC-2 | 90 | 0.171% | 0.062% | Component Gains |
| NGCC-3 | 90 | -0.003% | -0.053% | Component Gains |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| NGCC-2 | `pqf_pike_batch16` | 5.167% |
| NGCC-2 | `pqf_pike_batch4` | 2.308% |
| NGCC-2 | `pqf_pike_batch64` | 12.243% |
| NGCC-2 | `pqf_pike_field_mul` | 2.268% |
| NGCC-2 | `pqf_pike_field_sqr` | -0.127% |
| NGCC-2 | `pqf_pike_fp2_inv` | -0.084% |
| NGCC-2 | `pqf_pike_fp2_mul` | -1.900% |
| NGCC-2 | `pqf_pike_fp2_sqr` | 1.014% |
| NGCC-3 | `pqf_pike_batch16` | 3.586% |
| NGCC-3 | `pqf_pike_batch4` | 1.051% |
| NGCC-3 | `pqf_pike_batch64` | 7.003% |
| NGCC-3 | `pqf_pike_field_mul` | 0.403% |
| NGCC-3 | `pqf_pike_field_sqr` | 3.251% |
| NGCC-3 | `pqf_pike_fp2_inv` | -0.192% |
| NGCC-3 | `pqf_pike_fp2_mul` | -0.516% |
| NGCC-3 | `pqf_pike_fp2_sqr` | -1.607% |

The final sources passed build and module-loading checks, and end-to-end performance collection for the candidate is complete. Additional API, ABI, KAT, and model validation stopped at the user's request; existing records retain their actual scope, and this adoption does not claim full functional validation. Each parameter set used 90 samples per side in 3 batches of 30, with 1 warmup call per side per batch. Loading checks call only open/info/close.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/pike-deep-field-r273`
- `<cache>/pqforge-arm-optimization/round2-resume/pike-deep-field-r273/full-publication-evidence-f0958f153af2c3735b07be6cab357a4375bfa9975988ac024c82ac3eb9e69733.json`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.


## Further optimization of the adopted implementation

The submitted 13×59 / 26×60-bit Montgomery representations and exact lazy outputs are preserved. NGCC-3 uses AArch64 multiplication with two carry chains and caches the low 13 input limbs. Squaring retains the submitted implementation; exponentiation and encoding conversions use the same multiplication.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| NGCC-3 | 1.048× | 1.044× | 90 |

Sources: [field_expanded_3.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_expanded_3.c) · [modarith_p1534.inc](../../../../vendor/ngcc-opt-aarch64/kem-31/modarith_p1534.inc) · [asm/mont3.S](../../../../vendor/ngcc-opt-aarch64/kem-31/asm/mont3.S).

Adopted multiplication kernels passed 8,000 ASan/UBSan and guarded comparisons covering exact raw outputs, in-place inputs and equal operands. Random field products and Fp/Fp2/batch-inversion probes were also compared in the actual modules.

Ratios compare with the published AArch64 implementation at task start. Apple M4 Pro/macOS, one thread, no CPU pinning, three alternating-order batches per side, serial formal measurements and 56-byte messages. End-to-end sums the three API times in each sample. The final CSV directly contains the adopted µs data and cycles estimated at 4.5 GHz.

Full paired API comparisons passed 12 cases checking output bytes, lengths, statuses and DRNG; all 1 full parameter-specific KATs passed.

For 6 mutated ciphertext cases, both baseline and optimized modules triggered the submitted `point_ratio` assertion. Isolated child processes confirmed matching SIGABRT behavior. This inherited behavior is preserved and is not reported as a normal error-code return.

Complete evidence is retained at `<cache>/pqforge-arm-optimization/qube-pike-trine`: `final/kem-31/<parameter>/receipt.json`, `optimized/kem-31/kem-31.build.json`, `baseline.json`, `api-diff.json` and `kat.json`. SHA-256 binds sources, modules, KAT artifacts and raw samples.
