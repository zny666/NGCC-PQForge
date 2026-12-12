# FlexTree (sign-11) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Flextree-160f | 0.71x | 9 |
| Flextree-160s | 0.86x | 9 |
| Flextree-256f | 0.80x | 9 |
| Flextree-256s | 0.79x | 9 |
| Flextree-384f | 1.15x | 9 |
| Flextree-384s | 1.27x | 9 |
| Flextree-512f | 1.39x | 9 |
| Flextree-512s | 1.25x | 9 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-11/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Single-lane auxiliary SM3 interleaves message scheduling and round computation, preserving the original auxiliary hash and random number interfaces. Four-lane compression preloads round constants and shortens round dependency chains.

WOTS^C leaf generation groups independent chains while preserving chain lengths, signature extraction positions, and public-key ordering. PORS deep leaves, short leaves, and tree levels are generated in batches, retaining the reference implementation's existing precomputed combinatorial mapping. Fixed-length PRF, thash1, and thash2 use batched SM3; the 64-byte public-seed prefix is reused within each call, and long outputs preserve the original XOF counters. Small binomial coefficients use exact division through odd modular inverses after removing powers of two, exclusively on the existing bounded 64-bit path.

160f uses an eight-lane kernel for WOTS and PORS: two preexpanded message schedules allow two four-lane states to run interleaved. Other parameters use four lanes. WOTS counter search evaluates four candidates and selects the first successful value in the original order, retaining the search limit.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-11/asm/sm3.S) and [asm/sm3x8.S](../../../../vendor/ngcc-opt-aarch64/sign-11/asm/sm3x8.S). Fixed-length batch interfaces: [batch.h](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/batch.h) and [batch8.h](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/batch8.h).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the retained auxiliary interface replacements. Every parameter also replaces its own `wotsx1.c`, `pors_fp.c`, and `merkle.c`; the configuration contains the complete mapping, include paths, and compiler definitions. Reference sources remain read-only.

| Parameter Set | Integrated Sources |
| --- | --- |
| Flextree-160s | [glue/Flextree-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160s/auxfunc.c)<br>[glue/Flextree-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160s/drng.c) |
| Flextree-160f | [glue/Flextree-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160f/auxfunc.c)<br>[glue/Flextree-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160f/drng.c) |
| Flextree-256s | [glue/Flextree-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256s/auxfunc.c)<br>[glue/Flextree-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256s/drng.c) |
| Flextree-256f | [glue/Flextree-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256f/auxfunc.c)<br>[glue/Flextree-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256f/drng.c) |
| Flextree-384s | [glue/Flextree-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384s/auxfunc.c)<br>[glue/Flextree-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384s/drng.c) |
| Flextree-384f | [glue/Flextree-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384f/auxfunc.c)<br>[glue/Flextree-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384f/drng.c) |
| Flextree-512s | [glue/Flextree-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512s/auxfunc.c)<br>[glue/Flextree-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512s/drng.c) |
| Flextree-512f | [glue/Flextree-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512f/auxfunc.c)<br>[glue/Flextree-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512f/drng.c) |

## Performance Data

The [performance CSV](../../comparison.csv) records the adopted implementation's per-operation timings and sample counts, calculated from the nine optimized samples per parameter in the final paired measurements below. Timings are in µs; cycle counts assume a 4.5 GHz frequency.

The relative-performance denominator is a fresh build of the previously optimized AArch64 sources frozen at task start. The complete flow sums keygen, sign, and verify. Final confirmation collects three batches of three samples per parameter, paired in AB/BA order, with both wall-clock mean and median speedups reaching 1.5x. The paired collector checks deterministic output equivalence and retains every sample.

All eight parameters passed frozen-source rebuilds and sequential paired confirmation with nine samples each. Both wall-clock mean and median speedups reached the 1.5x target against the frozen adopted implementation. Collection used one thread, `nice 19`, and the macOS background task policy without CPU pinning. Deterministic inputs restart in each batch, so the nine measurements cover three distinct public-output checksums.

| Parameter | Complete-flow mean speedup | Complete-flow median speedup | N |
| --- | ---: | ---: | ---: |
| Flextree-160s | 1.6392x | 1.6269x | 9 |
| Flextree-160f | 1.8855x | 1.8362x | 9 |
| Flextree-256s | 1.5895x | 1.6440x | 9 |
| Flextree-256f | 1.7020x | 1.7191x | 9 |
| Flextree-384s | 1.8256x | 1.8289x | 9 |
| Flextree-384f | 1.7686x | 1.7863x | 9 |
| Flextree-512s | 2.0415x | 2.0571x | 9 |
| Flextree-512f | 2.1811x | 2.2176x | 9 |

Cache root: `<cache>/pqforge-arm-optimization/relative-1p5-20261207/flextree/final/`. `source/sign-11/` contains the source snapshot, `source-sha256.json` fingerprints sources, `sign-11.build.json` records build inputs and module hashes, and `parent-confirmation.json` lists the final paired receipts. Each `pair-<parameter>-3b/receipt.json` links raw samples, baseline and optimized modules, and build records. An independent audit recomputes the mean and median speedups and checks source, build, module, sample-file, and collector hashes.

Eight-lane compression passed 1,000 randomized differential cases against the four-lane kernel. Exact binomial division was checked for `n=0..429271` and `j=1..63` wherever the recurrence result fits 64 bits. Validation for this change covers these targeted checks and the final pairs' built-in validation and public-output comparisons.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
