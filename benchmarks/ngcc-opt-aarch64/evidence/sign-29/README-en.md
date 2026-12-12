# Tins (sign-29) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Tins128 | 0.72x | 9 |
| Tins256 | 0.57x | 9 |
| Tins512 | 0.68x | 9 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-29/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

GF(2^12) multiplication and vector scaling use assembly with reduction by x^12+x^3+1. NEON processes multiple 12-bit elements at a time and supports in-place vector output.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

This optimization groups four independent inputs in leaf commitments and polynomial expansion so the four-lane compression kernel runs within the complete flow. [drng4.h](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/drng4.h) batches DRNG initialization and generation while updating each lane's state independently; groups containing an excluded node process the remaining nodes in their original scalar order. [leaf4.h](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/leaf4.h) and [commit4.h](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/commit4.h) batch fixed-length leaf commitments. Auxiliary hashing in Tins256/512 reuses the fixed HMAC key's compressed ipad/opad states and retains the original message bit length for padding and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-29/asm/sm3.S), [asm/gf12.S](../../../../vendor/ngcc-opt-aarch64/sign-29/asm/gf12.S).

ISA requirements declared by the configuration: `FEAT_PMULL`, `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Tins128 | [auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/auxfunc.c), [drng.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/drng.c), [ff_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/ff_arith.c), [bavc_commit.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/bavc_commit.c) |
| Tins256 | [auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/auxfunc.c), [drng.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/drng.c), [ff_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/ff_arith.c), [bavc_commit.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/bavc_commit.c) |
| Tins512 | [auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/auxfunc.c), [drng.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/drng.c), [ff_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/ff_arith.c), [bavc_commit.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/bavc_commit.c) |

## Performance Data

The [performance CSV](../../comparison.csv) records the adopted implementation's per-operation timings and sample counts, calculated from the nine optimized samples per parameter in the final paired measurements below. Timings are in µs; cycle counts are estimates based on an assumed 4.5 GHz frequency.

The denominator for this comparison is a rebuilt module from the optimized AArch64 sources frozen at task start. The complete flow is the sum of keygen, sign and verify. Each parameter has three batches of three samples, paired in AB/BA order, with both wall-clock mean and median required to reach 1.5x. All three parameters passed after a frozen-source rebuild and sequential pairing. Measurements use one thread, `nice 19` and the macOS background task policy, without CPU affinity. Deterministic inputs restart each batch, so nine measurements cover three distinct public-output checksums.

| Parameter | Complete-flow mean speedup | Complete-flow median speedup | N |
| --- | ---: | ---: | ---: |
| Tins128 | 2.3419x | 2.4329x | 9 |
| Tins256 | 2.1645x | 2.0751x | 9 |
| Tins512 | 2.4702x | 2.5498x | 9 |

The cache root is `<cache>/pqforge-arm-optimization/relative-1p5-20261207/tins/final/`. `sign-29.build.json` records source inputs and module digests; `component-diff.json` binds focused differentials to all three final modules; `parent-confirmation.json` lists the final paired receipts. Each `pair-<parameter>-3b/receipt.json` links raw samples, baseline/optimized modules and build records. An independent audit verifies these digests and recomputes both mean and median.

Focused differentials cover four-lane DRNG initialization, full state, non-byte-aligned generation and excluded lanes, leaf commitments, fixed HMAC prefixes and XOF boundary bit lengths. Final paired built-in validation and public-output comparisons passed, with every sample retained. See the [performance index](../../README-en.md) for the validation scope and measurement conditions.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
