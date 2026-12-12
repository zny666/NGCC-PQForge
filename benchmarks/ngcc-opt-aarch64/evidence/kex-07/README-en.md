# NEV-AKE (kex-07) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.21x | 90 |
| NEV_AKE_1024_769 | 1.20x | 90 |
| NEV_AKE_1024_769_C | 1.36x | 90 |
| NEV_AKE_2048_1409 | 1.67x | 90 |
| NEV_AKE_2048_769 | 1.74x | 90 |
| NEV_AKE_2048_769_C | 1.83x | 90 |
| NEV_AKE_512_1409 | 1.30x | 90 |
| NEV_AKE_512_769 | 1.17x | 90 |
| NEV_AKE_512_769_C | 1.27x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-07/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse NTTs for the nine parameter sets use eight-lane NEON. Four-lane exact Karatsuba is integrated from NEV-AKE's own sources, preserving int32 wraparound, int16 truncation, and the layouts of protocol messages and internal state.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kex-07/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| NEV_AKE_512_769_C | [NEV-AKE-C1-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C1-c_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_1024_769_C | [NEV-AKE-C2-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C2-c_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_2048_769_C | [NEV-AKE-C3-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C3-c_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_512_1409 | [NEV-AKE-R1_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-R1_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_1024_1409 | [NEV-AKE-R2_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-R2_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_2048_1409 | [NEV-AKE-R3_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-R3_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_512_769 | [NEV-AKE-C1_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C1_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_1024_769 | [NEV-AKE-C2_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C2_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_2048_769 | [NEV-AKE-C3_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C3_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| NEV_AKE_1024_1409 | 90 | 1.921% | -0.214% | Component Gains |
| NEV_AKE_1024_769 | 90 | 2.753% | 2.524% | Paired Measurements |
| NEV_AKE_1024_769_C | 90 | 0.826% | 0.287% | Component Gains |
| NEV_AKE_2048_1409 | 90 | 8.223% | 7.505% | Paired Measurements |
| NEV_AKE_2048_769 | 90 | 8.383% | 8.680% | Paired Measurements |
| NEV_AKE_2048_769_C | 90 | 5.944% | 6.121% | Paired Measurements |
| NEV_AKE_512_1409 | 90 | 8.919% | 11.926% | Paired Measurements |
| NEV_AKE_512_769 | 90 | 2.376% | -0.644% | Component Gains |
| NEV_AKE_512_769_C | 90 | 8.583% | 10.524% | Paired Measurements |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| NEV_AKE_1024_1409 | `poly_mont2_inverse` | 21.032% |
| NEV_AKE_1024_1409 | `poly_mont_mul` | 36.805% |
| NEV_AKE_1024_769 | `poly_mont2_inverse` | 14.689% |
| NEV_AKE_1024_769 | `poly_mont_mul` | 34.084% |
| NEV_AKE_1024_769_C | `poly_mont2_inverse` | 14.596% |
| NEV_AKE_1024_769_C | `poly_mont_mul` | 34.155% |
| NEV_AKE_2048_1409 | `poly_mont2_inverse` | 27.431% |
| NEV_AKE_2048_1409 | `poly_mont_mul` | 39.007% |
| NEV_AKE_2048_769 | `poly_mont2_inverse` | 22.237% |
| NEV_AKE_2048_769 | `poly_mont_mul` | 39.180% |
| NEV_AKE_2048_769_C | `poly_mont2_inverse` | 22.184% |
| NEV_AKE_2048_769_C | `poly_mont_mul` | 38.950% |
| NEV_AKE_512_1409 | `poly_mont2_inverse` | 12.558% |
| NEV_AKE_512_1409 | `poly_mont_mul` | 32.763% |
| NEV_AKE_512_769 | `poly_mont2_inverse` | 0.487% |
| NEV_AKE_512_769 | `poly_mont_mul` | 2.378% |
| NEV_AKE_512_769_C | `poly_mont2_inverse` | 1.186% |
| NEV_AKE_512_769_C | `poly_mont_mul` | 0.907% |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/nev-ake-deep-poly-r259`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
