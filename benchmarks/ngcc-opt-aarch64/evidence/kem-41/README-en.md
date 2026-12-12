# ZEN (kem-41) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ZEN_128 | 1.72x | 90 |
| ZEN_256 | 1.50x | 90 |
| ZEN_512 | 1.59x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-41/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Forward and inverse NTTs for all three parameter sets use eight-lane NEON with vectorized short stages. The final inverse-transform stage is fused with scaling and writeback, preserving int16 truncation at each step.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-41/asm/sm3.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| ZEN_128 | [ZEN_128_ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-41/ZEN_128_ntt.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-41/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-41/drng_asm.c) |
| ZEN_256 | [ZEN_256_ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-41/ZEN_256_ntt.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-41/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-41/drng_asm.c) |
| ZEN_512 | [ZEN_512_ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-41/ZEN_512_ntt.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-41/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-41/drng_asm.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| ZEN_128 | 90 | 12.866% | 13.651% | Paired Measurements |
| ZEN_256 | 90 | 10.042% | 11.819% | Paired Measurements |
| ZEN_512 | 90 | 8.425% | 7.608% | Paired Measurements |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/zen-deep-ntt-r252`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
