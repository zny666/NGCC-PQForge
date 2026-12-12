# SQIsignTriangle (sign-27) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| SQIsignTriangle_lvl1 | 1.02x | 90 |
| SQIsignTriangle_lvl2 | 1.07x | 90 |
| SQIsignTriangle_lvl5 | 1.09x | 90 |
| SQIsignTriangle_lvl6 | 1.11x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-27/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-27/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| SQIsignTriangle_lvl1 | [glue/SQIsignTriangle_lvl1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl1/auxfunc.c)<br>[glue/SQIsignTriangle_lvl1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl1/drng.c) |
| SQIsignTriangle_lvl2 | [glue/SQIsignTriangle_lvl2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl2/auxfunc.c)<br>[glue/SQIsignTriangle_lvl2/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl2/drng.c) |
| SQIsignTriangle_lvl5 | [glue/SQIsignTriangle_lvl5/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl5/auxfunc.c)<br>[glue/SQIsignTriangle_lvl5/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl5/drng.c) |
| SQIsignTriangle_lvl6 | [glue/SQIsignTriangle_lvl6/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl6/auxfunc.c)<br>[glue/SQIsignTriangle_lvl6/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl6/drng.c) |

## Performance Data

The [performance CSV](../../comparison.csv) records per-operation timings and sample counts for the adopted implementation. Timings are in µs; cycles are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.

## Adopted Results

All four parameters retain the exact frozen adopted baseline and its original
CSV performance. Inline-classic fp2 had only one-sample screening evidence,
which does not establish a robust gain; field assembly, fused fp2 and predicate
trials are also excluded. All four selected current-source modules rebuilt
successfully. No new full API/KAT/model suite was run.

The selection, final module hashes, build reports and input closures are in
`<cache>/pqforge-arm-optimization/relative-1p5-20261207/publication/sq26-27/selection.json`.
Unused trials are archived with hashes under `unused-trials/` in the same cache.
