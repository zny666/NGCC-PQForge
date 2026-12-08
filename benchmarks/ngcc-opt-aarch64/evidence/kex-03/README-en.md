# CreTAKE (kex-03) Optimization Notes

[中文](README.md)

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-03/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse transforms for ZEN, PolarLAC, and BiT embedded in the protocol use NEON for each parameter set. Their respective moduli, transform depths, and integer representatives are preserved; noncanonical inputs to 32-bit BiT retain the scalar path.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kex-03/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| CreTAKE-K2K-PLAC128 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/POLARLAC-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-128/ntt_neon.c) |
| CreTAKE-K2K-ZEN128 | [ZEN_128_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_128_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2S-PLAC128-BiT128<br>CreTAKE-S2K-BiT128-PLAC128<br>CreTAKE-S2S-BiT128-ePLAC128 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-128/ntt_neon.c)<br>[retained/POLARLAC-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-128/ntt_neon.c) |
| CreTAKE-K2S-ZEN128-BiT128<br>CreTAKE-S2K-BiT128-ZEN128<br>CreTAKE-S2S-BiT128-eZEN128 | [ZEN_128_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_128_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-128/ntt_neon.c) |
| CreTAKE-K2K-PLAC256 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/POLARLAC-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-256/ntt_neon.c) |
| CreTAKE-K2K-ZEN256 | [ZEN_256_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_256_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2S-PLAC256-BiT256<br>CreTAKE-S2K-BiT256-PLAC256<br>CreTAKE-S2S-BiT256-ePLAC256 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-256/ntt_neon.c)<br>[retained/POLARLAC-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-256/ntt_neon.c) |
| CreTAKE-K2S-ZEN256-BiT256<br>CreTAKE-S2K-BiT256-ZEN256<br>CreTAKE-S2S-BiT256-eZEN256 | [ZEN_256_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_256_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-256/ntt_neon.c) |
| CreTAKE-K2K-PLAC512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/POLARLAC-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-512/ntt_neon.c) |
| CreTAKE-K2K-PLAC512Star | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2K-ZEN512 | [ZEN_512_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_512_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2S-PLAC512-BiT512<br>CreTAKE-S2K-BiT512-PLAC512<br>CreTAKE-S2S-BiT512-ePLAC512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-512/ntt_neon.c)<br>[retained/POLARLAC-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-512/ntt_neon.c) |
| CreTAKE-K2S-ZEN512-BiT512<br>CreTAKE-S2K-BiT512-ZEN512<br>CreTAKE-S2S-BiT512-eZEN512 | [ZEN_512_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_512_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-512/ntt_neon.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| CreTAKE-K2K-PLAC128 | 90 | 0.810% | -0.545% | Component Gains |
| CreTAKE-K2K-PLAC256 | 90 | -0.367% | 0.666% | Component Gains |
| CreTAKE-K2K-PLAC512 | 90 | 1.492% | 2.227% | Paired Measurements |
| CreTAKE-K2K-ZEN128 | 90 | 5.278% | 7.516% | Paired Measurements |
| CreTAKE-K2K-ZEN256 | 90 | 2.936% | 2.750% | Paired Measurements |
| CreTAKE-K2K-ZEN512 | 90 | 0.847% | 0.961% | Component Gains |
| CreTAKE-K2S-PLAC128-BiT128 | 90 | -0.110% | -0.609% | Component Gains |
| CreTAKE-K2S-PLAC256-BiT256 | 90 | 2.015% | 1.950% | Paired Measurements |
| CreTAKE-K2S-PLAC512-BiT512 | 90 | 1.726% | 0.590% | Component Gains |
| CreTAKE-K2S-ZEN128-BiT128 | 90 | 0.728% | 3.507% | Component Gains |
| CreTAKE-K2S-ZEN256-BiT256 | 90 | -5.311% | 0.797% | Component Gains |
| CreTAKE-K2S-ZEN512-BiT512 | 90 | 2.895% | 2.253% | Paired Measurements |
| CreTAKE-S2K-BiT128-PLAC128 | 90 | 0.033% | 3.547% | Component Gains |
| CreTAKE-S2K-BiT128-ZEN128 | 90 | 0.609% | 1.680% | Component Gains |
| CreTAKE-S2K-BiT256-PLAC256 | 90 | 1.793% | 1.361% | Paired Measurements |
| CreTAKE-S2K-BiT256-ZEN256 | 90 | 2.567% | 3.447% | Paired Measurements |
| CreTAKE-S2K-BiT512-PLAC512 | 90 | 3.546% | 3.213% | Paired Measurements |
| CreTAKE-S2K-BiT512-ZEN512 | 90 | 4.612% | 4.666% | Paired Measurements |
| CreTAKE-S2S-BiT128-ePLAC128 | 90 | 0.434% | 1.271% | Component Gains |
| CreTAKE-S2S-BiT128-eZEN128 | 90 | 1.088% | -0.702% | Component Gains |
| CreTAKE-S2S-BiT256-ePLAC256 | 90 | 3.662% | 3.843% | Paired Measurements |
| CreTAKE-S2S-BiT256-eZEN256 | 90 | 3.009% | 2.001% | Paired Measurements |
| CreTAKE-S2S-BiT512-ePLAC512 | 90 | 4.441% | 5.283% | Paired Measurements |
| CreTAKE-S2S-BiT512-eZEN512 | 90 | 2.961% | 3.324% | Paired Measurements |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| CreTAKE-K2K-PLAC128 | `con_poly_intt` | -34.694% |
| CreTAKE-K2K-PLAC128 | `con_poly_ntt` | 3.580% |
| CreTAKE-K2K-PLAC128 | `mq_poly_intt` | -21.716% |
| CreTAKE-K2K-PLAC128 | `mq_poly_ntt` | 8.101% |
| CreTAKE-K2K-PLAC256 | `con_poly_intt` | -18.736% |
| CreTAKE-K2K-PLAC256 | `con_poly_ntt` | 16.065% |
| CreTAKE-K2K-PLAC256 | `mq_poly_intt` | -15.835% |
| CreTAKE-K2K-PLAC256 | `mq_poly_ntt` | 17.301% |
| CreTAKE-K2K-PLAC512 | `con_poly_intt` | 21.420% |
| CreTAKE-K2K-PLAC512 | `con_poly_ntt` | 33.488% |
| CreTAKE-K2K-PLAC512 | `mq_poly_intt` | 26.312% |
| CreTAKE-K2K-PLAC512 | `mq_poly_ntt` | 31.841% |
| CreTAKE-K2K-ZEN128 | `poly_intt` | 59.087% |
| CreTAKE-K2K-ZEN128 | `poly_ntt` | 60.076% |
| CreTAKE-K2K-ZEN128 | `poly_ntt_mq` | 62.285% |
| CreTAKE-K2K-ZEN256 | `poly_intt` | 46.988% |
| CreTAKE-K2K-ZEN256 | `poly_ntt` | 45.477% |
| CreTAKE-K2K-ZEN256 | `poly_ntt_mq` | 47.373% |
| CreTAKE-K2K-ZEN512 | `poly_intt` | 39.812% |
| CreTAKE-K2K-ZEN512 | `poly_ntt` | 36.162% |
| CreTAKE-K2K-ZEN512 | `poly_ntt_mq` | 41.040% |
| CreTAKE-K2S-PLAC128-BiT128 | `con_poly_intt` | -31.410% |
| CreTAKE-K2S-PLAC128-BiT128 | `con_poly_ntt` | 1.805% |
| CreTAKE-K2S-PLAC128-BiT128 | `mq_poly_intt` | -25.890% |
| CreTAKE-K2S-PLAC128-BiT128 | `mq_poly_ntt` | -2.078% |
| CreTAKE-K2S-PLAC128-BiT128 | `ntt_forward` | 9.463% |
| CreTAKE-K2S-PLAC128-BiT128 | `ntt_inverse` | 0.244% |
| CreTAKE-K2S-PLAC128-BiT128 | `ntt_montgomery_lift` | -0.654% |
| CreTAKE-K2S-PLAC256-BiT256 | `con_poly_intt` | -14.935% |
| CreTAKE-K2S-PLAC256-BiT256 | `con_poly_ntt` | 18.111% |
| CreTAKE-K2S-PLAC256-BiT256 | `mq_poly_intt` | -9.067% |
| CreTAKE-K2S-PLAC256-BiT256 | `mq_poly_ntt` | 14.262% |
| CreTAKE-K2S-PLAC256-BiT256 | `ntt_forward` | 30.957% |
| CreTAKE-K2S-PLAC256-BiT256 | `ntt_inverse` | 30.268% |
| CreTAKE-K2S-PLAC256-BiT256 | `ntt_montgomery_lift` | 35.902% |
| CreTAKE-K2S-PLAC512-BiT512 | `con_poly_intt` | 25.389% |
| CreTAKE-K2S-PLAC512-BiT512 | `con_poly_ntt` | 34.827% |
| CreTAKE-K2S-PLAC512-BiT512 | `mq_poly_intt` | 24.231% |
| CreTAKE-K2S-PLAC512-BiT512 | `mq_poly_ntt` | 32.057% |
| CreTAKE-K2S-PLAC512-BiT512 | `ntt_forward` | 23.964% |
| CreTAKE-K2S-PLAC512-BiT512 | `ntt_inverse` | 21.970% |
| CreTAKE-K2S-PLAC512-BiT512 | `ntt_montgomery_lift` | 30.621% |
| CreTAKE-K2S-ZEN128-BiT128 | `ntt_forward` | 10.802% |
| CreTAKE-K2S-ZEN128-BiT128 | `ntt_inverse` | 0.341% |
| CreTAKE-K2S-ZEN128-BiT128 | `ntt_montgomery_lift` | -1.181% |
| CreTAKE-K2S-ZEN256-BiT256 | `ntt_forward` | 22.213% |
| CreTAKE-K2S-ZEN256-BiT256 | `ntt_inverse` | 30.450% |
| CreTAKE-K2S-ZEN256-BiT256 | `ntt_montgomery_lift` | 33.502% |
| CreTAKE-K2S-ZEN512-BiT512 | `ntt_forward` | 23.805% |
| CreTAKE-K2S-ZEN512-BiT512 | `ntt_inverse` | 20.105% |
| CreTAKE-K2S-ZEN512-BiT512 | `ntt_montgomery_lift` | 30.125% |
| CreTAKE-S2K-BiT128-PLAC128 | `con_poly_intt` | -33.160% |
| CreTAKE-S2K-BiT128-PLAC128 | `con_poly_ntt` | 3.572% |
| CreTAKE-S2K-BiT128-PLAC128 | `mq_poly_intt` | -27.286% |
| CreTAKE-S2K-BiT128-PLAC128 | `mq_poly_ntt` | 9.315% |
| CreTAKE-S2K-BiT128-PLAC128 | `ntt_forward` | 11.069% |
| CreTAKE-S2K-BiT128-PLAC128 | `ntt_inverse` | 0.289% |
| CreTAKE-S2K-BiT128-PLAC128 | `ntt_montgomery_lift` | -0.095% |
| CreTAKE-S2K-BiT128-ZEN128 | `ntt_forward` | 10.684% |
| CreTAKE-S2K-BiT128-ZEN128 | `ntt_inverse` | 0.932% |
| CreTAKE-S2K-BiT128-ZEN128 | `ntt_montgomery_lift` | -1.461% |
| CreTAKE-S2K-BiT256-PLAC256 | `con_poly_intt` | -14.891% |
| CreTAKE-S2K-BiT256-PLAC256 | `con_poly_ntt` | 13.322% |
| CreTAKE-S2K-BiT256-PLAC256 | `mq_poly_intt` | -12.832% |
| CreTAKE-S2K-BiT256-PLAC256 | `mq_poly_ntt` | 15.367% |
| CreTAKE-S2K-BiT256-PLAC256 | `ntt_forward` | 30.467% |
| CreTAKE-S2K-BiT256-PLAC256 | `ntt_inverse` | 29.741% |
| CreTAKE-S2K-BiT256-PLAC256 | `ntt_montgomery_lift` | 33.673% |
| CreTAKE-S2K-BiT256-ZEN256 | `ntt_forward` | 31.217% |
| CreTAKE-S2K-BiT256-ZEN256 | `ntt_inverse` | 30.200% |
| CreTAKE-S2K-BiT256-ZEN256 | `ntt_montgomery_lift` | 34.885% |
| CreTAKE-S2K-BiT512-PLAC512 | `con_poly_intt` | 25.185% |
| CreTAKE-S2K-BiT512-PLAC512 | `con_poly_ntt` | 34.487% |
| CreTAKE-S2K-BiT512-PLAC512 | `mq_poly_intt` | 25.315% |
| CreTAKE-S2K-BiT512-PLAC512 | `mq_poly_ntt` | 32.560% |
| CreTAKE-S2K-BiT512-PLAC512 | `ntt_forward` | 23.742% |
| CreTAKE-S2K-BiT512-PLAC512 | `ntt_inverse` | 21.662% |
| CreTAKE-S2K-BiT512-PLAC512 | `ntt_montgomery_lift` | 30.217% |
| CreTAKE-S2K-BiT512-ZEN512 | `ntt_forward` | 23.401% |
| CreTAKE-S2K-BiT512-ZEN512 | `ntt_inverse` | 20.995% |
| CreTAKE-S2K-BiT512-ZEN512 | `ntt_montgomery_lift` | 30.001% |
| CreTAKE-S2S-BiT128-ePLAC128 | `con_poly_intt` | -31.957% |
| CreTAKE-S2S-BiT128-ePLAC128 | `con_poly_ntt` | 1.321% |
| CreTAKE-S2S-BiT128-ePLAC128 | `mq_poly_intt` | -23.994% |
| CreTAKE-S2S-BiT128-ePLAC128 | `mq_poly_ntt` | 6.513% |
| CreTAKE-S2S-BiT128-ePLAC128 | `ntt_forward` | 9.950% |
| CreTAKE-S2S-BiT128-ePLAC128 | `ntt_inverse` | 0.600% |
| CreTAKE-S2S-BiT128-ePLAC128 | `ntt_montgomery_lift` | -0.263% |
| CreTAKE-S2S-BiT128-eZEN128 | `ntt_forward` | 9.571% |
| CreTAKE-S2S-BiT128-eZEN128 | `ntt_inverse` | 0.740% |
| CreTAKE-S2S-BiT128-eZEN128 | `ntt_montgomery_lift` | -0.334% |
| CreTAKE-S2S-BiT256-ePLAC256 | `con_poly_intt` | -15.601% |
| CreTAKE-S2S-BiT256-ePLAC256 | `con_poly_ntt` | 16.557% |
| CreTAKE-S2S-BiT256-ePLAC256 | `mq_poly_intt` | -14.997% |
| CreTAKE-S2S-BiT256-ePLAC256 | `mq_poly_ntt` | 16.354% |
| CreTAKE-S2S-BiT256-ePLAC256 | `ntt_forward` | 30.265% |
| CreTAKE-S2S-BiT256-ePLAC256 | `ntt_inverse` | 29.269% |
| CreTAKE-S2S-BiT256-ePLAC256 | `ntt_montgomery_lift` | 33.325% |
| CreTAKE-S2S-BiT256-eZEN256 | `ntt_forward` | 31.603% |
| CreTAKE-S2S-BiT256-eZEN256 | `ntt_inverse` | 29.846% |
| CreTAKE-S2S-BiT256-eZEN256 | `ntt_montgomery_lift` | 34.068% |
| CreTAKE-S2S-BiT512-ePLAC512 | `con_poly_intt` | 25.788% |
| CreTAKE-S2S-BiT512-ePLAC512 | `con_poly_ntt` | 34.139% |
| CreTAKE-S2S-BiT512-ePLAC512 | `mq_poly_intt` | 26.110% |
| CreTAKE-S2S-BiT512-ePLAC512 | `mq_poly_ntt` | 32.786% |
| CreTAKE-S2S-BiT512-ePLAC512 | `ntt_forward` | 24.052% |
| CreTAKE-S2S-BiT512-ePLAC512 | `ntt_inverse` | 21.041% |
| CreTAKE-S2S-BiT512-ePLAC512 | `ntt_montgomery_lift` | 29.845% |
| CreTAKE-S2S-BiT512-eZEN512 | `ntt_forward` | 23.480% |
| CreTAKE-S2S-BiT512-eZEN512 | `ntt_inverse` | 21.073% |
| CreTAKE-S2S-BiT512-eZEN512 | `ntt_montgomery_lift` | 30.398% |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/cretake-deep-embedded-r270`
- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/cretake-deep-embedded-r270/full-publication-evidence-ddec691ad21f60966b2959f6cd3c3b69321bfab3e44476ff8b877b25ae3a5ad3.json`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
