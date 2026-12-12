# SQIsign2D-push1/2 (sign-26) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| SQIsign2D-lvl1 | 0.32x | 9 |
| SQIsign2D-lvl2 | 0.53x | 9 |
| SQIsign2D-lvl3 | 0.27x | 9 |
| SQIsign2D-lvl4 | 0.24x | 9 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-26/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-26/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

The adopted implementation also uses four-bit public-exponent windows in
`glue/fp.c`, sparse Montgomery reduction in `glue/montgomery.c`, private
per-level field and fused C fp2 kernels, and exact LLL square reuse in
`glue/lll.c`. Lvl1 additionally selects `asm/mont4.S` and portable
`asm/native_addsub4.S`. The certified LLL source SHA-256 is
`4f7c18116d5f2cadf4bb569a24a43b9f0701169b4e59bca0a6dac75bd77503fc`;
its original precision and live recurrence are retained. Interval LLL,
direct-sqrt and untested integer fusion are excluded.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the hash/RNG wrappers. Each level also integrates private `fp2.c`, `fused3_fp2.h` and its `fp_<prime>.c` under the same glue directory, plus the common arithmetic files above. The configuration is the complete source recipe, including include paths and compiler definitions.

| Parameter Set | Integrated Sources |
| --- | --- |
| SQIsign2D-lvl1 | [glue/SQIsign2D-lvl1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl1/auxfunc.c)<br>[glue/SQIsign2D-lvl1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl1/drng.c) |
| SQIsign2D-lvl2 | [glue/SQIsign2D-lvl2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl2/auxfunc.c)<br>[glue/SQIsign2D-lvl2/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl2/drng.c) |
| SQIsign2D-lvl3 | [glue/SQIsign2D-lvl3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl3/auxfunc.c)<br>[glue/SQIsign2D-lvl3/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl3/drng.c) |
| SQIsign2D-lvl4 | [glue/SQIsign2D-lvl4/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl4/auxfunc.c)<br>[glue/SQIsign2D-lvl4/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl4/drng.c) |

## Performance Data

The [performance CSV](../../comparison.csv) records per-operation timings and sample counts from the nine optimized samples in the final pairs below. Timings are in µs; cycles are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.

## Adopted Results

Final wall-clock gains are relative to the already optimized AArch64 implementation frozen at task start. End-to-end time sums keygen, sign and verify. Collection uses one thread, `nice 19` and macOS background task policy, without CPU pinning.

| Parameter | Mean Speedup | Median Speedup | Paired Samples |
| --- | ---: | ---: | ---: |
| SQIsign2D-lvl1 | 1.503551x | 1.468096x | 9 per side |
| SQIsign2D-lvl2 | 1.148871x | 1.146057x | 9 per side |
| SQIsign2D-lvl3 | 1.256321x | 1.287523x | 9 per side |
| SQIsign2D-lvl4 | 1.326302x | 1.351933x | 9 per side |

All four selected current-source modules rebuilt successfully after cleanup.
Targeted exact field multiply/square and fp2 multiply/square checks passed,
including boundary inputs, aliases and independent fp2 integer math; lvl1
native add/sub passed 41,024 cases per operation with independent math.
All three batches of three paired samples passed built-in public validation.
The existing certified exact LLL evidence is retained. No new full
API/KAT/model suite was run.

Receipts, source snapshots, module hashes, build reports, input closures and
actual final statistics are recorded in
`<cache>/pqforge-arm-optimization/relative-1p5-20261207/publication/sq26-27/selection.json`.
Unused trials are archived with hashes under `unused-trials/` in the same cache.
Gains use all final samples. All four parameters improve both mean and median;
none reaches 1.5x in both statistics.
