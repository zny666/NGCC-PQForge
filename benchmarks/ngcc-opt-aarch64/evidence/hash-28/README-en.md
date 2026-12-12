# XRH-1 (hash-28) Full Hash Optimization

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| XRH-1-1024 | 1.19x | 90 |
| XRH-1-512 | 2.60x | 90 |
| XRH-1-768 | 1.40x | 90 |

The adopted implementation covers `XRH-1-512`, `XRH-1-768`, and `XRH-1-1024`. Integration is defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-28/implementation.json), and the assembly entry point is [asm/xrh.S](../../../../vendor/ngcc-opt-aarch64/hash-28/asm/xrh.S).

## Optimization Method

The two nine-round transformations in EDMC are inlined into the original absorption flow, allowing the compiler to reduce function calls, state stores, and reloads. The submitted S-box, MDS, round constants, round count, capacity feedback, full `volatile` initial-state snapshot, padding, partial-byte handling, and squeezing rules are preserved.

Squeezing retains a separate eighteen-round entry point. Full unrolling, a SIMD state layout, hand-written GPR round transformations, and short-shift instruction candidates were not adopted; the final implementation uses cross-function inlining while retaining the loops. `asm/xrh.S` wraps the original public round entry point; the improvement comes from EDMC inlining rather than this jump instruction.

## End-to-End Performance

Measurements ran single-threaded on Apple M4 Pro/macOS without hard CPU affinity, with both sides using `QOS_CLASS_USER_INITIATED`. Compilation used Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`; the AArch64 build tool added the target ISA and system compatibility configuration to the full modules.

The public NGCC hash API was tested with 56-byte messages using alternating paired measurements in the same process. Each side used exactly **90 groups**, with **262144 full hash calls** per group; group duration was divided by the call count to obtain per-call time. Timing covered full absorption, permutation, padding, and squeezing. All groups were retained, with no discarded samples or additional warmup. Timings below are in ns/call.

| Parameter Set | Reference Wall-Time Mean | Adopted Wall-Time Mean | Mean Time Reduction | Reference Wall-Time Median | Adopted Wall-Time Median | Median Time Reduction |
|---|---:|---:|---:|---:|---:|---:|
| XRH-1-512 | 252.617245 | 249.101215 | 1.391841% | 252.111197 | 248.755215 | 1.331151% |
| XRH-1-768 | 738.583581 | 729.067815 | 1.288380% | 737.195412 | 727.035601 | 1.378171% |
| XRH-1-1024 | 1953.729773 | 1934.985154 | 0.959427% | 1950.926224 | 1932.413101 | 0.948940% |

| Parameter Set | Process CPU Mean Time Reduction | Process CPU Median Time Reduction |
|---|---:|---:|
| XRH-1-512 | 1.455997% | 1.361082% |
| XRH-1-768 | 1.332641% | 1.395647% |
| XRH-1-1024 | 0.954823% | 0.933967% |

The gains are small and apply to the message length, platform, and build conditions stated above. All three parameter sets improved both the means and medians of wall time and process CPU time. See the [complete CSV](../../comparison.csv) for final per-operation statistics.

## Output Checks and Reproduction

The [paired measurement tool](../../../../tools/benchmark_xrh_paired.c) reuses the public API calls, hash output checks, and result-writing logic from the [NGCC measurement tool](../../../../tools/ngcc_runner.c). Each group compares deterministic output digests from the reference and adopted implementations; all 90 groups for each of the three parameter sets passed. Validation in this round was limited to the output checks built into the full hash measurement tool.

Build the reference and adopted modules first, then compile and run the tool:

```sh
clang -O2 -Iinclude -Itools tools/benchmark_xrh_paired.c \
  -L/path/to/pqforge/lib -lpqforge -Wl,-rpath,/path/to/pqforge/lib \
  -o /path/to/cache/benchmark-xrh
/path/to/cache/benchmark-xrh reference.so optimized.so \
  /path/to/cache/reference.json /path/to/cache/optimized.json 0
```

The last argument is the starting order of the pair, `0` or `1`. The tool uses exactly 90 groups per side, and the JSON retains raw wall/process CPU group timings, call counts, normalized timings, and output digests.

Full samples, the tools actually executed, build records, and source and module digests are stored outside the workspace:

`<cache>/pqforge-arm-optimization/niike-xrh-current/xrh90/`

Build records for the adopted modules are in the sibling `xrh-external-report/` directory; the modules are in `xrh-external-build/`.

| Parameter Set | Adopted Module SHA-256 |
|---|---|
| XRH-1-512 | `ff0ce91dd7ed9df931acd5348436b867a86cfe905f4268dd014ccb3fd1ab0865` |
| XRH-1-768 | `2e488cfa450b492cd5d859a591461951ac25fe902c80033310f1b84b33475c81` |
| XRH-1-1024 | `42950981cde30c0399552cb7b04afc62f104c4e8583a8fc9e5f1d6faa0f32c5b` |

The adopted C source files for all three parameter sets have identical contents and SHA-256 `9bd947f443e73ac669f8dd6bd9448b0ed665eefd83626e943d8b770b58c32427`; the shared parameter header supplies the parameter differences. The assembly file has SHA-256 `f1ad00ff02cde047fb04411d4a52b79abf5ffcfb00a5130774065a6057f5edea`. Full input digests are in the build records.

This algorithm's evidence directory publishes only the README files.
