# Origami (sign-18) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Origami-128 | 1.42x | 9 |
| Origami-256 | 0.48x | 9 |
| Origami-384 | 0.97x | 9 |
| Origami-512 | 1.01x | 9 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-18/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

AES-128 CTR uses four AESE/AESMC streams and preserves the zero IV and final 32-bit big-endian counter. AES-256 ECB and both key schedules also use hardware instructions. The implementation is [aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/aes_neon.c).

GF(16) addition and subtraction use XOR. NEON zip expands each coefficient refill in the original low/high nibble order, and public-map and signing-system construction read complete segments. Residual positions follow the original modular index incrementally, skipping segments with no residual entries. GF(16) dot products reduce byte polynomial products by `x^4+x+1`. Public-variable products are reused within each zone, while signing retains the original permutation-to-column mapping. The shared entry is [gf_fast.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/gf_fast.c), with the core in [origami_core.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/origami_core.c).

Assembly entry points: [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-18/asm/sm3.S).

Public affine streams bound the final XOF output by the GF(16) elements consumed by each equation, preserving the original 4096-byte chunk boundary, block counter, and input. Short chunks retain low-then-high nibble order; a scalar backward tail handles lengths that are not multiples of 16 bytes.

Signing caches the current zone's coefficients after their first generation and residual replacement, then reuses them on retries within that signature. Coefficients depend only on the current key and zone; each retry still recomputes its linear system and solution. The cache is capped at 16 MiB and released at the end of the zone. Larger zones or allocation failures use the original streaming path.

ISA requirements declared by the configuration: `FEAT_SHA3`, `FEAT_AES`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists parameter-specific hash and randomness wrappers. All four sets share the AES and GF(16) cores above, selecting the submitted constants through their corresponding headers. The configuration specifies every replacement, include path, and compiler definition.

| Parameter Set | Integrated Sources |
| --- | --- |
| Origami-128 | [glue/Origami-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-128/auxfunc.c)<br>[glue/Origami-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-128/drng.c) |
| Origami-256 | [glue/Origami-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-256/auxfunc.c)<br>[glue/Origami-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-256/drng.c) |
| Origami-384 | [glue/Origami-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-384/auxfunc.c)<br>[glue/Origami-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-384/drng.c) |
| Origami-512 | [glue/Origami-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-512/auxfunc.c)<br>[glue/Origami-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-512/drng.c) |

## Performance Data

The baseline is the AArch64 implementation adopted at the start of this optimization. Three alternating paired batches collect three samples per side per batch with a 56-byte message. Each API operation uses one thread; end-to-end time sums keygen, sign, and verify. All four sets exceed 1.5× in both WALL mean and median.

| Parameter | Samples per side | Mean speedup | Incremental median speedup |
| --- | ---: | ---: | ---: |
| Origami-128 | 9 | 2.6032× | 2.5123× |
| Origami-256 | 9 | 3.1196× | 3.3747× |
| Origami-384 | 9 | 1.7759× | 1.7724× |
| Origami-512 | 9 | 1.7544× | 1.8004× |

Each parameter passes 224 native AES differential cases and 105 short-output XOF prefix checks. The actual GF(16) vector helpers pass 1,356 differential cases, and coefficient streams pass 54 boundary cases. Origami-256 cached and regenerated signing systems match in 28 cases across every zone and changing inputs. Paired public-output checks match. Parent verification rereads raw samples and checks build receipts, module hashes, and the full source dependency closure.

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

See the [performance index](../../README-en.md) for the validation scope and measurement conditions. This page describes the method based on the currently integrated sources; conclusions from separate full API/KAT validation are documented in the corresponding cached records.

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
