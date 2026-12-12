# BiT (sign-02) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BiT-128 | 1.07x | 90 |
| BiT-256 | 1.03x | 90 |
| BiT-512 | 1.03x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-02/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

The 128/256 sets use eight-lane int16 NEON NTTs, while 512 uses four-lane int32. High-word Montgomery multiplication is combined with vectorization of short stages, and final scaling is fused with writeback, preserving lazy reduction and narrowing semantics.

Assembly entry points: [asm/butterfly.S](../../../../vendor/ngcc-opt-aarch64/sign-02/asm/butterfly.S), [asm/butterfly256.S](../../../../vendor/ngcc-opt-aarch64/sign-02/asm/butterfly256.S), [asm/butterfly512.S](../../../../vendor/ngcc-opt-aarch64/sign-02/asm/butterfly512.S).

ISA requirements declared by the configuration: `AdvSIMD`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| BiT-128 | [BiT-128_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-02/BiT-128_ntt.c) |
| BiT-256 | [BiT-256_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-02/BiT-256_ntt.c) |
| BiT-512 | [BiT-512_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-02/BiT-512_ntt.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| BiT-128 | 90 | 8.433% | 8.242% | Paired Measurements |
| BiT-256 | 90 | 5.680% | 5.323% | Paired Measurements |
| BiT-512 | 90 | 5.454% | 7.087% | Paired Measurements |

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/bit-deep-highword-ntt-r256`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
