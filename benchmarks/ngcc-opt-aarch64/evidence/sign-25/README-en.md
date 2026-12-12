# SQIsign2D2 (sign-25) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| SQISign2Dsquare-Level1-eff_compressed | 0.28x | 9 |
| SQISign2Dsquare-Level1-eff_uncompressed | 1.00x | 90 |
| SQISign2Dsquare-Level1-sec_compressed | 0.25x | 9 |
| SQISign2Dsquare-Level1-sec_uncompressed | 1.02x | 90 |
| SQISign2Dsquare-Level2-eff_compressed | 0.20x | 9 |
| SQISign2Dsquare-Level2-eff_uncompressed | 0.98x | 90 |
| SQISign2Dsquare-Level2-sec_compressed | 1.00x | 90 |
| SQISign2Dsquare-Level2-sec_uncompressed | 0.99x | 90 |
| SQISign2Dsquare-Level3-eff_compressed | 0.24x | 9 |
| SQISign2Dsquare-Level3-eff_uncompressed | 0.98x | 90 |
| SQISign2Dsquare-Level3-sec_compressed | 0.99x | 90 |
| SQISign2Dsquare-Level3-sec_uncompressed | 0.98x | 90 |
| SQISign2Dsquare-Level5-eff_compressed | 0.29x | 9 |
| SQISign2Dsquare-Level5-eff_uncompressed | 0.99x | 90 |
| SQISign2Dsquare-Level5-sec_compressed | 1.03x | 90 |
| SQISign2Dsquare-Level5-sec_uncompressed | 1.00x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-25/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Auxiliary SM3 uses the AArch64 kernel. For compressed parameter sets, a separate fp.c bridge preserves the field selection, swap, encoding, and Montgomery conversion interfaces.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

### Adopted Field Mechanisms

Five compressed parameter sets use the independently measured implementations below. The other 11 retain their previously adopted configuration and sources.
All five retain SM3 integration and use private field replacements and [reused LLL temporaries](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/lll.c). LLL integer arithmetic, floating-point precision, and rounding rules are preserved.

| Parameter (`SQISign2Dsquare-` prefix) | Adopted Mechanism |
| --- | --- |
| Level1-eff_compressed | [p255 Montgomery assembly](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/montgomery_p255.S), four-wide-product extension-field multiplication, and specialized extension-field squaring. [Stackless add/sub leaf functions](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/native_addsub_p255.S) load inputs before writing and apply canonical conditional reduction. |
| Level1-sec_compressed | The [p271 field kernel](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/fp_p271.c) uses native wide-integer carries and sparse `p+1` Montgomery reduction, retaining the original extension-field formulas. |
| Level2-eff_compressed | Sparse p320 Montgomery arithmetic and [three-product extension-field multiplication](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/fused3_fp2.h): `ac`, `bd`, and `(a+b)(c+d)`, with sum carries and canonical reduction preserved. |
| Level3-eff_compressed | [Symmetric p511 Comba squaring](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/fp_p511.c) computes each cross product once, doubles it with its 129th bit preserved, and applies sparse reduction. |
| Level5-eff_compressed | [Symmetric p1024 Comba squaring](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/fp_p1024.c), preserving full carries and canonical output. |

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists common hashing and encoding integration; additional field mechanisms appear above. The configuration defines the complete replacement list, include paths, and compiler definitions.

| Parameter Set | Integrated Sources |
| --- | --- |
| SQISign2Dsquare-Level1-eff_uncompressed | [glue/SQISign2Dsquare-Level1-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_uncompressed/drng.c) |
| SQISign2Dsquare-Level1-eff_compressed | [glue/SQISign2Dsquare-Level1-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level1-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/fp.c) |
| SQISign2Dsquare-Level1-sec_uncompressed | [glue/SQISign2Dsquare-Level1-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_uncompressed/drng.c) |
| SQISign2Dsquare-Level1-sec_compressed | [glue/SQISign2Dsquare-Level1-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level1-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/fp.c) |
| SQISign2Dsquare-Level2-eff_uncompressed | [glue/SQISign2Dsquare-Level2-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_uncompressed/drng.c) |
| SQISign2Dsquare-Level2-eff_compressed | [glue/SQISign2Dsquare-Level2-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level2-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/fp.c) |
| SQISign2Dsquare-Level2-sec_uncompressed | [glue/SQISign2Dsquare-Level2-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_uncompressed/drng.c) |
| SQISign2Dsquare-Level2-sec_compressed | [glue/SQISign2Dsquare-Level2-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level2-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/fp.c) |
| SQISign2Dsquare-Level3-eff_uncompressed | [glue/SQISign2Dsquare-Level3-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-eff_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/fp.c) |
| SQISign2Dsquare-Level3-eff_compressed | [glue/SQISign2Dsquare-Level3-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/fp.c) |
| SQISign2Dsquare-Level3-sec_uncompressed | [glue/SQISign2Dsquare-Level3-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-sec_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/fp.c) |
| SQISign2Dsquare-Level3-sec_compressed | [glue/SQISign2Dsquare-Level3-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/fp.c) |
| SQISign2Dsquare-Level5-eff_uncompressed | [glue/SQISign2Dsquare-Level5-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-eff_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/fp.c) |
| SQISign2Dsquare-Level5-eff_compressed | [glue/SQISign2Dsquare-Level5-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/fp.c) |
| SQISign2Dsquare-Level5-sec_uncompressed | [glue/SQISign2Dsquare-Level5-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-sec_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/fp.c) |
| SQISign2Dsquare-Level5-sec_compressed | [glue/SQISign2Dsquare-Level5-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/fp.c) |

## Performance Data

The complete KeyGen+Sign+Verify paired measurements for the five newly adopted parameter sets are below. The denominator is the already optimized AArch64 implementation adopted at task start. Each side has three batches of three samples; all nine samples contribute to the statistics. Measurement uses one thread, `nice 19` and macOS background task policy without hard CPU affinity.

| Parameter (`SQISign2Dsquare-` prefix) | Mean Speedup | Median Speedup |
| --- | ---: | ---: |
| Level1-eff_compressed | 1.206× | 1.188× |
| Level1-sec_compressed | 1.036× | 1.076× |
| Level2-eff_compressed | 1.284× | 1.312× |
| Level3-eff_compressed | 1.153× | 1.168× |
| Level5-eff_compressed | 1.240× | 1.198× |

All 16 final parameter modules built successfully. The five changed parameters passed nine field differentials, independent base-field arithmetic, carry boundaries, and left/right/all-operand alias checks. p320 additionally passed independent extension-field Montgomery boundary checks. Public outputs matched in every final paired run. This verification covers builds, targeted field differentials, and complete-flow paired measurements; no additional full API/ABI, KAT, or model suites were run. The 11 unchanged parameters retain their existing performance data.

The [performance CSV](../../comparison.csv) records per-operation timings and sample counts, using the nine final optimized samples for the five changed parameters. Timings are in µs; cycles are estimates based on an assumed 4.5 GHz frequency. All five parameters improve performance and remain below 1.5x.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. Final receipts, build reports, module and source hashes are recorded in `<cache>/pqforge-arm-optimization/relative-1p5-20261207/publication/sq25/selection.json`; unused trials are archived with hashes under `unused-trials/` in the same cache.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
