# Aigis-Sig+ (sign-01) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Aigis-sig1 | 1.72x | 90 |
| Aigis-sig2 | 1.48x | 90 |
| Aigis-sig3 | 2.06x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-01/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The NTT and pointwise multiplication use exact signed 2^32 Montgomery vector arithmetic. Sig2/Sig3 integrates four-lane SM3 data transposition. Sig3 sparse accumulation is unrolled in groups of four vectors, preserving cross-slot carries and the order of overlapping inputs. SHAKE uses register-resident Keccak.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/arithmetic.S), [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/sm3.S), [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/keccak.S), [asm/sparse.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/sparse.S), [asm/sampler.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/sampler.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Aigis-sig1 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/drng_asm.c)<br>[fips202_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/fips202_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/ntt_asm.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/poly_asm.c)<br>[pspm_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/pspm_asm.c) |
| Aigis-sig2<br>Aigis-sig3 | [auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-01/auxfunc_neon.c)<br>[drng_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-01/drng_neon.c)<br>[fips202_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/fips202_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/ntt_asm.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/poly_asm.c)<br>[pspm_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/pspm_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| Aigis-sig3 | 90 | 4.209% | 3.606% | Paired Measurements |

| Parameter Set | Component | Component Mean Time Reduction |
| --- | --- | ---: |
| Aigis-sig3 | `pqf_aigis_add32-512` | 35.398% |
| Aigis-sig3 | `pqf_aigis_add64-128` | 32.994% |
| Aigis-sig3 | `pqf_aigis_add64-64` | 28.559% |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/aigis-deep-sparse-final-r250`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
