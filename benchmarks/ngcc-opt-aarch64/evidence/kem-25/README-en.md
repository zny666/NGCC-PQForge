# NEV (kem-25) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_1024_1409_ICCS | 1.57x | 90 |
| NEV_1024_3329_ICCS | 1.61x | 90 |
| NEV_1024_769_C_ICCS | 1.46x | 90 |
| NEV_1024_769_ICCS | 1.32x | 90 |
| NEV_2048_1409_ICCS | 1.33x | 90 |
| NEV_2048_3329_ICCS | 1.69x | 90 |
| NEV_2048_769_C_ICCS | 1.49x | 90 |
| NEV_2048_769_ICCS | 1.35x | 90 |
| NEV_512_1409_ICCS | 1.63x | 90 |
| NEV_512_3329_ICCS | 1.60x | 90 |
| NEV_512_769_C_ICCS | 0.91x | 90 |
| NEV_512_769_ICCS | 1.38x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-25/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse NTTs use eight-lane NEON. Parameter sets select four-lane exact Karatsuba, with vectorized cubic polynomial multiplication and doubled multiplication while preserving int32 wraparound, Montgomery's int16 return value, and degree-three Barrett truncation.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-25/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| NEV_512_769_C_ICCS<br>NEV_1024_769_C_ICCS<br>NEV_512_3329_ICCS<br>NEV_2048_3329_ICCS<br>NEV_1024_769_ICCS | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_2048_769_C_ICCS | [NEV-C3-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-C3-c_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_512_1409_ICCS | [NEV-R1_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-R1_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_1024_1409_ICCS | [NEV-R2_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-R2_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_2048_1409_ICCS | [NEV-R3_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-R3_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_1024_3329_ICCS | [NEV-D2_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-D2_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_512_769_ICCS | [NEV-C1_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-C1_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_2048_769_ICCS | [NEV-C3_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-C3_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| NEV_1024_1409_ICCS | 90 | 4.287% | 5.425% | Paired Measurements |
| NEV_1024_3329_ICCS | 90 | 6.627% | 8.539% | Paired Measurements |
| NEV_2048_1409_ICCS | 90 | 7.835% | 9.064% | Paired Measurements |
| NEV_2048_769_C_ICCS | 90 | 2.918% | 5.276% | Paired Measurements |
| NEV_2048_769_ICCS | 90 | 4.843% | 5.196% | Paired Measurements |
| NEV_512_1409_ICCS | 90 | 3.730% | 3.456% | Paired Measurements |
| NEV_512_769_ICCS | 90 | 3.708% | 7.308% | Paired Measurements |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/nev-deep-karatsuba-r257`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
