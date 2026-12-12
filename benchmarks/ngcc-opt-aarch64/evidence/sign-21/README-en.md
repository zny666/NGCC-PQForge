# ReSolveD-ɑ (sign-21) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 5.80x | 9 |
| ReSolveD-alpha-160s | 9.19x | 9 |
| ReSolveD-alpha-256f | 5.06x | 9 |
| ReSolveD-alpha-256s | 11.09x | 9 |
| ReSolveD-alpha-384f | 1.19x | 9 |
| ReSolveD-alpha-384s | 1.17x | 9 |
| ReSolveD-alpha-512f | 0.74x | 9 |
| ReSolveD-alpha-512s | 0.54x | 9 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-21/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Field multiplication uses PMULL and the original field reduction, with a dedicated kernel for the 384-bit field. AES encryption uses AESE/AESMC; the PRG, TCCR, and universal-hash bridges share these underlying arithmetic operations.

All eight parameter sets share [enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c), [prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c), and [tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c). Key expansion computes AESE SubWord in contiguous 32-bit words and stores the submitted round-key layout. Wider Rijndael blocks retain the original row shifts and use equivalent xtime MixColumns expressions. The 512-bit sets use PMULL arithmetic from [fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c); SHACAL-2 uses SHA-256 round instructions and preserves the block cipher's absence of feed-forward.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-21/asm/sm3.S).

[quicksilver.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/quicksilver.c) builds a 16-entry XOR subset table for every four authenticated columns. Proving and verification select one entry using four public matrix coefficients; prover noise bits use the corresponding parity table. Partial groups read only valid bits. Tables are built and released within each call, and their indices depend only on the public matrix, preserving field elements and authentication relations.

ISA requirements declared by the configuration: `FEAT_SHA3`, `FEAT_AES`, `FEAT_PMULL`, `FEAT_SHA256`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists parameter-specific wrappers and selected field bridges. All eight sets use the shared enc/prg/tccr sources above; the 512-bit sets also use fields.c. The configuration specifies every replacement, include path, and compiler definition.

| Parameter Set | Integrated Sources |
| --- | --- |
| ReSolveD-alpha-160f | [glue/ReSolveD-alpha-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160f/auxfunc.c)<br>[glue/ReSolveD-alpha-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160f/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-160s | [glue/ReSolveD-alpha-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160s/auxfunc.c)<br>[glue/ReSolveD-alpha-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160s/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-256f | [glue/ReSolveD-alpha-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256f/auxfunc.c)<br>[glue/ReSolveD-alpha-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256f/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-256s | [glue/ReSolveD-alpha-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256s/auxfunc.c)<br>[glue/ReSolveD-alpha-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256s/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-384f | [asm/gf384.S](../../../../vendor/ngcc-opt-aarch64/sign-21/asm/gf384.S)<br>[glue/ReSolveD-alpha-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384f/auxfunc.c)<br>[glue/ReSolveD-alpha-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384f/drng.c)<br>[glue/ReSolveD-alpha-384f/universal_hashing.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384f/universal_hashing.c)<br>[glue/gf384/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/gf384/fields.c) |
| ReSolveD-alpha-384s | [asm/gf384.S](../../../../vendor/ngcc-opt-aarch64/sign-21/asm/gf384.S)<br>[glue/ReSolveD-alpha-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384s/auxfunc.c)<br>[glue/ReSolveD-alpha-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384s/drng.c)<br>[glue/ReSolveD-alpha-384s/universal_hashing.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384s/universal_hashing.c)<br>[glue/gf384/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/gf384/fields.c) |
| ReSolveD-alpha-512f | [glue/ReSolveD-alpha-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512f/auxfunc.c)<br>[glue/ReSolveD-alpha-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512f/drng.c) |
| ReSolveD-alpha-512s | [glue/ReSolveD-alpha-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512s/auxfunc.c)<br>[glue/ReSolveD-alpha-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512s/drng.c) |

## Performance Data

The baseline is the AArch64 implementation adopted at the start of this optimization. Three alternating paired batches collect three samples per side per batch with a 56-byte message. Each API operation uses one thread; end-to-end time sums keygen, sign, and verify. All eight sets exceed 1.5× in both WALL mean and median.

| Parameter | Samples per side | Mean speedup | Incremental median speedup |
| --- | ---: | ---: | ---: |
| ReSolveD-alpha-160f | 9 | 2.1004× | 2.2166× |
| ReSolveD-alpha-160s | 9 | 2.5161× | 2.3873× |
| ReSolveD-alpha-256f | 9 | 2.0273× | 2.1300× |
| ReSolveD-alpha-256s | 9 | 2.3622× | 2.4302× |
| ReSolveD-alpha-384f | 9 | 6.5348× | 6.5226× |
| ReSolveD-alpha-384s | 9 | 6.7875× | 6.9525× |
| ReSolveD-alpha-512f | 9 | 2.1723× | 2.1190× |
| ReSolveD-alpha-512s | 9 | 1.8730× | 1.9178× |

Each parameter passes 512 native block-cipher differential cases covering AES-192, AES-256, Rijndael-256, and SHACAL-2. The actual matrix helpers pass 768 native differential cases covering 160/256/384/512-bit authenticated values, noise bits, authentication keys, unaligned rows, and partial four-column groups. Paired public-output checks match. Parent verification rereads raw samples and checks build receipts, module hashes, and the full source dependency closure.

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
