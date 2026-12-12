# Chinith (sign-05) Optimization Evidence

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| sm4th_d3_128f_loose | 12.22x | 9 |
| sm4th_d3_128f_tight | 2.91x | 9 |
| sm4th_d3_128s_loose | 13.78x | 9 |
| sm4th_d3_128s_tight | 0.73x | 9 |
| sm4th_em_d2_128f_loose | 15.42x | 9 |
| sm4th_em_d2_128f_tight | 0.74x | 9 |
| sm4th_em_d2_128s_loose | 13.28x | 9 |
| sm4th_em_d2_128s_tight | 0.53x | 9 |
| ublockith_d3_256f | 1.11x | 9 |
| ublockith_d3_256s | 0.68x | 9 |
| ublockith_em_d3_256f | 0.90x | 9 |
| ublockith_em_d3_256s | 0.70x | 9 |
| vistrutith_d3_512f | 25.43x | 9 |
| vistrutith_d3_512s | 25.49x | 3 |

In the adoption evaluation, all 14 parameter sets met the 1.5x target for both end-to-end WALL mean and median against the frozen task-start optimized AArch64 baseline; the table above instead uses the unoptimized reference.

## Integrated Optimization

- Retain PMULL/Karatsuba field multiplication and the original reduction polynomials.
- SM4: register-only nibble tables map its original GF(256) representation to the AES field; AESE implements inversion with the exact original affine maps.
- Vistrutith: AESE/AESMC replace software AES rounds, preserving key order, final-round semantics and counter construction.
- uBlock: NEON register nibble tables implement the original substitution and diffusion.
- Tight SM4/uBlock: four independent Ballet keys are expanded and encrypted in two NEON banks. SHA3 XAR fuses XOR/rotation; uBlock commitment/long streams reuse each key schedule.
- H1 uses four independent SM3 states with the original HMAC, pseudohash512/1024 cascade and domain bytes. H2_3 trial hashing shares the common prefix state and retains little-endian trial counters, domain 11 and the original XOF block-one suffix.
- Tight SM4 d3 caches only public linear-map coefficient conjugates under once initialization; witness-byte embedding stays on the arithmetic path.

The [configuration](../../../../vendor/ngcc-opt-aarch64/sign-05/implementation.json) lists the per-parameter source overrides. Owned assembly is `asm/inverse_sm4.S` and `asm/sm3.S`. Required features: `FEAT_PMULL`, `FEAT_AES`, `FEAT_SHA3`.

## Measurement

Apple M4 Pro, arm64, macOS 26.5.1. A single worker runs serially under `python3 tools/quiet_command.py --cores 4 --duty 1 -- ...`; the build uses one compiler job. Thirteen parameters have three paired batches with three samples per side per batch. At the user's request, Vistrutith 512s retains only the first complete paired batch, with three samples per side. Messages are 56 bytes, with alternating baseline/optimized batch order.

End-to-end time is key generation + signing + verification. In the adoption evaluation, mean speedup divides the two end-to-end WALL means and median speedup divides the end-to-end WALL medians, with the task-start optimized module frozen in `baseline.json` as the denominator. The canonical table above instead divides by the unoptimized reference, using the ratio of the sums of per-operation means.

| Parameter | Samples per Side | WALL Mean Speedup | WALL Median Speedup |
| --- | ---: | ---: | ---: |
| `sm4th_em_d2_128f_loose` | 9 | 43.0403x | 49.2791x |
| `sm4th_d3_128f_loose` | 9 | 35.6258x | 32.9241x |
| `sm4th_d3_128f_tight` | 9 | 2.3605x | 2.4274x |
| `sm4th_d3_128s_loose` | 9 | 38.9033x | 40.9506x |
| `sm4th_d3_128s_tight` | 9 | 2.1689x | 2.1732x |
| `sm4th_em_d2_128f_tight` | 9 | 2.2284x | 2.5134x |
| `sm4th_em_d2_128s_loose` | 9 | 40.0902x | 40.4255x |
| `sm4th_em_d2_128s_tight` | 9 | 2.1582x | 2.2535x |
| `ublockith_d3_256f` | 9 | 2.5393x | 2.4527x |
| `ublockith_d3_256s` | 9 | 2.3580x | 2.3597x |
| `ublockith_em_d3_256f` | 9 | 2.2028x | 2.3447x |
| `ublockith_em_d3_256s` | 9 | 2.6066x | 2.5002x |
| `vistrutith_d3_512f` | 9 | 98.9193x | 111.3254x |
| `vistrutith_d3_512s` | 3 | 96.4211x | 96.5467x |

## Verification and Artifacts

The whole owned group was frozen before the final all-parameter rebuild. All final paired runs pass built-in validation and byte-derived public-output comparisons. Targeted hash-tail/H1/changed-PRG differentials pass 9,310 checks; their record binds the test script, successful execution/log, build reports, modules and source closures.

This group's measurement outputs are stored in the external cache.

Cache: `<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/chinith`

- `parent-confirmation.json`: all 14 results and evidence hashes.
- `final/group-freeze.json`: complete owned-group file hashes.
- `baseline/build/sign-05.build.json`, `final/build/sign-05.build.json`: both build receipts.
- `final/target-diff.json`, `final/target-diff-execution/`: targeted differential and bound execution artifacts.
- `final/pairs/<parameter>/receipt.json`: paired receipt, raw measurements and public-output evidence.

Frozen group SHA-256: `4c93f5b545ff8508bdda4bd5f565301a7f6d8b6e7e1f4d7b45671dcf36550bb8`.
