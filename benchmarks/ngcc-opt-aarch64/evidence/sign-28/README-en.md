# SYDO (sign-28) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| sydo_160f | 0.94x | 9 |
| sydo_160s | 0.88x | 9 |
| sydo_256f | 1.06x | 9 |
| sydo_256s | 1.06x | 9 |
| sydo_512f | 0.76x | 9 |
| sydo_512s | 0.56x | 9 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-28/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

All six parameter sets use PMULL for field multiplication, wide products, and Quicksilver accumulation with fixed multipliers. Binary fields of 64, 128, 192, and 256 bits and internal universal-hash products also use hardware carryless multiplication. Fixed-multiplier contexts store at most 64 bytes of the original multiplier, preserving the submitted polynomials and byte order.

AES key expansion uses AESE SubWord, and AES blocks use AESE/AESMC. Rijndael-192/256 register permutations undo AESE's four-column shift before applying the submitted six- or eight-column row map. The 512-bit BLAKE2s block cipher computes column and diagonal G operations in four NEON lanes. Explicit clearing uses volatile assembly stores with a memory clobber to retain the writes.

Shared sources are [field_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/field_pmull.c), [fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/fields_pmull.c), [uhash_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/uhash_pmull.c), [quicksilver_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/quicksilver_pmull.c), [aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/aes_neon.c), and [compat_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/compat_neon.c). The 512-bit sets additionally use [primitives_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/primitives_neon.c). Configuration and build records specify every dependency and replacement.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-28/asm/sm3.S).

ISA requirements declared by the configuration: `FEAT_SHA3`, `FEAT_PMULL`, `FEAT_AES`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists parameter-specific hash and randomness wrappers. Shared computational sources are linked above; include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| sydo_160f | [glue/sydo_160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/auxfunc.c)<br>[glue/sydo_160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/drng.c) |
| sydo_160s | [glue/sydo_160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160s/auxfunc.c)<br>[glue/sydo_160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160s/drng.c) |
| sydo_256f | [glue/sydo_256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256f/auxfunc.c)<br>[glue/sydo_256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256f/drng.c) |
| sydo_256s | [glue/sydo_256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256s/auxfunc.c)<br>[glue/sydo_256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256s/drng.c) |
| sydo_512f | [glue/sydo_512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512f/auxfunc.c)<br>[glue/sydo_512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512f/drng.c) |
| sydo_512s | [glue/sydo_512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512s/auxfunc.c)<br>[glue/sydo_512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512s/drng.c) |

## Performance Data

The baseline is the AArch64 implementation adopted at the start of this optimization. Three alternating paired batches contain three samples per side, using a 56-byte message and one thread per API operation. End-to-end time sums keygen, sign, and verify. All six WALL mean and median speedups exceed 1.5×.

| Parameter | Samples per side | Mean speedup | Incremental median speedup |
| --- | ---: | ---: | ---: |
| sydo_160f | 9 | 5.1683× | 5.2878× |
| sydo_160s | 9 | 5.5307× | 5.5018× |
| sydo_256f | 9 | 6.0246× | 6.0345× |
| sydo_256s | 9 | 6.5134× | 6.4338× |
| sydo_512f | 9 | 2.5575× | 2.5227× |
| sydo_512s | 9 | 1.6560× | 1.6373× |

Each 160/256-bit set passed 2,506 native differential cases, and each 512-bit set passed 2,634. Cases cover cipher blocks, key expansion, reduced and wide products, universal hashes, and 224 clearing length/offset boundaries. Paired public-output checks matched. The parent audit reread raw samples and verified build records, module hashes, and the complete source dependency closure.

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
