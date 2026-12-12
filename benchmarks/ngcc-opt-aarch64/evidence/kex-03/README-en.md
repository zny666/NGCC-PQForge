# CreTAKE (kex-03) Optimization Notes

[中文](README.md)

## End-to-end results

This candidate has 25 parameter sets, above the Markdown large-table limit; per-parameter values are in the [final CSV](../../comparison.csv). Caliber: exact ratio of the sums of per-operation means against the same platform's unoptimized reference baseline.

Median mean gain 1.47x, range 1.24x--2.32x.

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

The CSV details show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

[Per-parameter CSV](../../details/kex-03-end-to-end.csv) — 24 rows, preserving the original values and precision.

[Per-parameter CSV](../../details/kex-03-components.csv) — 111 rows, preserving the original values and precision.

The full author-provided KAT, API/RNG, integer or component models, page-boundary checks, ABI checks, standalone builds, and actual main-tree compilation dependency checks passed. Adoption evaluation used alternating measurements with matching seeds in the same process, with 90 samples per side (30 seed groups repeated over three rounds). Warmup counts are retained in the full cached records.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<external-evidence-cache>/round2-resume/cretake-deep-embedded-r270`
- `<external-evidence-cache>/round2-resume/cretake-deep-embedded-r270/full-publication-evidence-ddec691ad21f60966b2959f6cd3c3b69321bfab3e44476ff8b877b25ae3a5ad3.json`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
