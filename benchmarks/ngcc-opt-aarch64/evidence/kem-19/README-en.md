# Lore (kem-19) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 1.55x | 30 |
| Lore-SHAKE-L2 | 1.17x | 30 |
| Lore-SHAKE-L3 | 1.12x | 30 |
| Lore-SHAKE-L4 | 1.06x | 30 |
| Lore-SM3-L1 | 1.71x | 30 |
| Lore-SM3-L2 | 1.56x | 30 |
| Lore-SM3-L3 | 2.05x | 30 |
| Lore-SM3-L4 | 2.61x | 30 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-19/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Lore's NTT uses NEON butterflies. Low-bit convolution accumulates across 16 8-bit lanes, while larger multiplications retain the Karatsuba/Toom structure. The SHAKE path uses register-resident Keccak with EOR3/XAR/BCAX.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-19/asm/sm3.S), [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/kem-19/asm/keccak.S).

ISA requirements declared by the configuration: `FEAT_SHA3`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Lore-SHAKE-L1 | [glue/Lore-SHAKE-L1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L1/auxfunc.c)<br>[glue/Lore-SHAKE-L1/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L1/drng.c)<br>[glue/Lore-SHAKE-L1/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L1/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SHAKE-L2 | [glue/Lore-SHAKE-L2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L2/auxfunc.c)<br>[glue/Lore-SHAKE-L2/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L2/drng.c)<br>[glue/Lore-SHAKE-L2/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L2/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SHAKE-L3 | [glue/Lore-SHAKE-L3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L3/auxfunc.c)<br>[glue/Lore-SHAKE-L3/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L3/drng.c)<br>[glue/Lore-SHAKE-L3/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L3/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SHAKE-L4 | [glue/Lore-SHAKE-L4/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L4/auxfunc.c)<br>[glue/Lore-SHAKE-L4/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L4/drng.c)<br>[glue/Lore-SHAKE-L4/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L4/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L1 | [glue/Lore-SM3-L1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L1/auxfunc.c)<br>[glue/Lore-SM3-L1/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L1/drng.c)<br>[glue/Lore-SM3-L1/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L1/poly.c)<br>[glue/lore_sm3_wrapper.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/lore_sm3_wrapper.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L2 | [glue/Lore-SM3-L2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L2/auxfunc.c)<br>[glue/Lore-SM3-L2/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L2/drng.c)<br>[glue/Lore-SM3-L2/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L2/poly.c)<br>[glue/lore_sm3_wrapper.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/lore_sm3_wrapper.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L3 | [glue/Lore-SM3-L3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L3/auxfunc.c)<br>[glue/Lore-SM3-L3/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L3/drng.c)<br>[glue/Lore-SM3-L3/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L3/poly.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/sm3_xof.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_xof.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L4 | [glue/Lore-SM3-L4/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L4/auxfunc.c)<br>[glue/Lore-SM3-L4/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L4/drng.c)<br>[glue/Lore-SM3-L4/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L4/poly.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/sm3_xof.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_xof.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
