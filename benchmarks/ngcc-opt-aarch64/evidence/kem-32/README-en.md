# QCTM128 (kem-32) AArch64 optimization

[中文](README.md) · [Final CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/kem-32/implementation.json)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| QCTM128 | 1.62x | 15 |

Systematization expands each original matrix row into 19 cyclic rotations. The adopted implementation extracts, rotates, and stores 19-bit blocks, handling 64-bit word crossings and final-word padding explicitly. A contiguous allocation holds 97,109 rows; the original base remains available for release after row-pointer swaps. Stack word arrays and forward elimination compute block ranks while preserving rank values and pivot-search order. Systematic elimination reuses the 16 XOR combinations of each four pivot rows, selecting at most five combinations for 19 pivots. AdvSIMD assembly performs full-word XOR with exact tails.

| Operation | Reference mean (ms) | Optimized mean (ms) | Time reduction |
| --- | ---: | ---: | ---: |
| keygen | 7809.292 | 3713.052 | 52.45% |
| encaps | 2.555 | 2.580 | -0.96% |
| decaps | 817.879 | 819.791 | -0.23% |
| end_to_end | 8629.726 | 4535.423 | 47.44% |

The experiment uses 15 samples per side with alternating per-sample order. The reference is a freshly built `Reference_Implementation`; the adopted backend is `AArch64_Assembly`. Both use Clang and the same C options, including `-O2 -fwrapv -fno-strict-aliasing -march=armv8.4-a+crypto+sha3`. Host: Apple M4 Pro/macOS, single-threaded APIs, no hard CPU affinity. End-to-end time sums keygen, encaps, and decaps for each sample. Mean time falls 47.44%, median time 49.01%, and mean process CPU time 47.40%. CSV timings use µs, nearest-rank P95, sample standard deviation, and cycles estimated at 4.5 GHz. Overview ratios use the published per-platform reference tables; the paired reductions above use this experiment's reference samples.

ASan/UBSan matrix comparisons pass 24,480 block-rank cases and 384 systematization cases, including 203 failure paths. Coverage includes 1-, 3-, 7-, 19-, 31-, 63-, 64-, and 65-bit blocks, word crossings, nonzero padding, zero matrices, and rank-deficient matrices. XOR passes 402 guard-page boundary cases and 12 ABI checks. Complete API comparisons pass 21 cases across three seeds, comparing every public-key, secret-key, ciphertext, and shared-secret byte, return codes, output lengths, DRNG/AES CTR DRBG state after each API, and subsequent random bytes; ciphertext mutations and malformed lengths are included. Both builds pass all 10 QCTM128 KAT records with identical generated-file digests. Complete public-key/ciphertext checksums match for all 15 measurement pairs.

The overlay covers QCTM128. QCTM256 and QCTM512 retain their reference implementations. The final CSV adds four QCTM128 operation rows.

External evidence cache: `<cache>/pqforge-arm-optimization/qctm128-deep`. `pairs/candidate/QCTM128/receipt.json` and both raw sample files record Wall/CPU measurements; `build/` records modules, compiler options, and source digests; `kat/` contains complete KAT evidence. `check-receipt.json`, `check.log`, `api-diff.json`, and `abi.json` record validation. The repository retains adopted sources, the final CSV, and bilingual notes.
