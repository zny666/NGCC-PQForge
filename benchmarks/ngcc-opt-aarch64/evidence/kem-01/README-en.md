# Aigis-Enc+ (kem-01) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Aigis-enc1 | 1.49x | 90 |
| Aigis-enc2 | 1.81x | 90 |
| Aigis-enc3 | 1.92x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-01/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse NTTs use eight-lane NEON with exact Montgomery/Barrett arithmetic and vectorized short stages, preserving signed-integer, intermediate-difference, and int16 truncation semantics. Separate vector/multiplication kernels implement polynomial addition and subtraction, conversion to Montgomery form, and small multiplications.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/ntt_exact.S](../../../../vendor/ngcc-opt-aarch64/kem-01/asm/ntt_exact.S), [asm/karatsuba.S](../../../../vendor/ngcc-opt-aarch64/kem-01/asm/karatsuba.S), [asm/vector.S](../../../../vendor/ngcc-opt-aarch64/kem-01/asm/vector.S), [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-01/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Aigis-enc1<br>Aigis-enc2<br>Aigis-enc3 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-01/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-01/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-01/ntt_neon.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-01/poly_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| Aigis-enc1 | 90 | 4.284% | 3.105% | Paired Measurements |
| Aigis-enc2 | 90 | 5.520% | 5.710% | Paired Measurements |
| Aigis-enc3 | 90 | 5.049% | 6.516% | Paired Measurements |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| Aigis-enc1 | `invntt` | 57.978% |
| Aigis-enc1 | `ntt` | 64.992% |
| Aigis-enc2 | `invntt` | 57.204% |
| Aigis-enc2 | `ntt` | 64.284% |
| Aigis-enc3 | `invntt` | 59.069% |
| Aigis-enc3 | `ntt` | 65.235% |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/aigis-deep-paired-r248`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
