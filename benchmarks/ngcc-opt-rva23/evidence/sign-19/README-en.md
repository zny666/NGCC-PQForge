# sign-19 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Phoenix-SM3-128f | 3.09x | 15 |
| Phoenix-SM3-128s | 3.04x | 15 |
| Phoenix-SM3-192f | 3.76x | 15 |
| Phoenix-SM3-192s | 3.65x | 15 |
| Phoenix-SM3-256f | 3.32x | 15 |
| Phoenix-SM3-256s | 3.26x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-19/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Phoenix-SM3-128f | [sm3drng_Phoenix-SM3-128f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-128f.c) |
| Phoenix-SM3-128s | [sm3drng_Phoenix-SM3-128s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-128s.c) |
| Phoenix-SM3-192f | [sm3drng_Phoenix-SM3-192f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-192f.c) |
| Phoenix-SM3-192s | [sm3drng_Phoenix-SM3-192s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-192s.c) |
| Phoenix-SM3-256f | [sm3drng_Phoenix-SM3-256f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-256f.c) |
| Phoenix-SM3-256s | [sm3drng_Phoenix-SM3-256s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-256s.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Phoenix-SM3-128f | 3.09x | 15 |
| Phoenix-SM3-128s | 3.03x | 15 |
| Phoenix-SM3-192f | 3.76x | 15 |
| Phoenix-SM3-192s | 3.63x | 15 |
| Phoenix-SM3-256f | 3.32x | 15 |
| Phoenix-SM3-256s | 3.26x | 15 |
Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Parameter scope correction: restricted vs Wide-v1

The config previously declared `Phoenix-SM3-384f/384s/512f/512s`, but those are **`restricted`** in `benchmarks/data/rva23/performance.json` (`instance` is `null`) - officially restricted and not adoptable. The measurement tool correctly skipped them, so only 6 of the 10 declared parameters were measured. Those 4 parameters and their glue files have been removed from the config and the directory.

What is actually adoptable are the **`-PQForge-Wide-v1`** variants of the same names (4 modules, status `pass`, built with an extra `pqforge_sm3wide.c` and `-DALLOW_DEEP_TREES`). They **cannot reuse the existing glue**: their `sm3_drng.c` uses a different API (`sm3_inc_init`/`sm3_inc_blocks` with a 32-byte array state and an internal `crypto_hashblocks_sm3`), not the `sm3_bit_compress(unsigned int dgst[8], const unsigned char*, unsigned long long)` contract the shared kernel requires. Covering them needs new glue and is follow-up work.

This round's 6 parameters pass their full KATs; end-to-end 3.03-3.74x (192f/192s reach `target`).
