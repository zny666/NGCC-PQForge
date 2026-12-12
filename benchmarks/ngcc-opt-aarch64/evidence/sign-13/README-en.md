# GreatWall (sign-13) AArch64 Optimization Evidence

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| GreatWall128f | 1.21x | 9 |
| GreatWall128s | 1.46x | 9 |
| GreatWall192f | 2.40x | 9 |
| GreatWall192s | 2.65x | 9 |
| GreatWall256f | 3.20x | 9 |
| GreatWall256s | 2.59x | 9 |
| GreatWall512f | 1.61x | 9 |
| GreatWall512s | 0.92x | 9 |

In the adoption evaluation, all eight parameters exceeded 1.5x end-to-end WALL mean and median speedup against the frozen adopted implementation. That denominator is the already optimized AArch64 code adopted at task start, not the unoptimized reference used in the table above. Both sides were rebuilt using the same build tool. Each parameter has three paired batches of three samples per side, totaling nine samples per side.

## Optimization

- Finite fields: PMULL replaces software bitwise carryless multiplication in quadratic OWF constraints and VOLE universal hashing. GF(2^512) reduction folds words using the original modulus `x^512 + x^8 + x^5 + x^2 + 1`.
- Batch hashing: four independent messages occupy the four SM3 compression lanes, preserving XOF counters, padding, length encoding and output truncation. Short messages use a 128-byte inline buffer; longer messages retain dynamic growth.
- Challenge search: four consecutive counter candidates are generated together and checked in original scalar order. The first accepted result and counter-wrap behavior are preserved.
- VOLE key expansion: 128/192/256-bit AES uses AESE SubWord and wordwise XOR, writing round keys directly. The custom 512-bit key expansion formula is retained. Existing hardware AES/Rijndael encryption remains in use.

These changes follow local stack sampling of 128f, 192s, 128s and 512f/512s, focusing on paths shared by signing and verification.

Integration is defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-13/implementation.json). Each parameter uses its candidate-local `glue/<parameter>/preinclude.h`, loading `block.h`, `polynomials.h`, then `hash.h`. Include directories are relative. Required ISA features are `FEAT_SHA3`, `FEAT_AES` and `FEAT_PMULL`.

## End-to-End Results

End-to-end time is the sum of KeyGen, Sign and Verify within each sample. Speedup is baseline time divided by candidate time. Qualification uses both WALL statistics.

| Parameter | Samples per Side | WALL Mean Speedup | WALL Median Speedup |
| --- | ---: | ---: | ---: |
| GreatWall128f | 9 | 2.9495x | 2.8685x |
| GreatWall128s | 9 | 1.7344x | 1.8273x |
| GreatWall192f | 9 | 3.8784x | 3.8806x |
| GreatWall192s | 9 | 1.9709x | 2.0383x |
| GreatWall256f | 9 | 5.0931x | 5.0671x |
| GreatWall256s | 9 | 2.1308x | 1.9091x |
| GreatWall512f | 9 | 6.0103x | 6.4050x |
| GreatWall512s | 9 | 3.0907x | 2.8988x |

Measurements ran serially with one thread on Apple M4 Pro/macOS, without hard CPU affinity, using 56-byte messages and `CLOCK_MONOTONIC_RAW`. Builds, native differentials and measurements use `quiet_command --cores 4 --duty 1`, with no nested wrapper. Compilation retains the build tool's `-O2`, `-fno-strict-aliasing` and AArch64 crypto/SHA3 flags.

## Validation and Freeze

After freezing the entire source group, all eight modules were rebuilt and passed focused exact differentials: four carryless limb products, 512-bit reduction and multiplication, 64 complete AES round-key cases per parameter, 99 four-message XOF length combinations, and one seeded full public-key, secret-key and signature byte comparison. Paired measurements run the built-in public validation, including successful verification, modified-message rejection and matching public-output checksums.

Whole-group SHA-256:
`27aba1ae58cb09c8ef1a2e81eaf89305c3a8af3bdb1efc9a82005d252c32048b`

Compiled-input closure SHA-256:
`f1c49268acb2cf1275d95bc7f5bedcf4743813aafcac7239c2278d20768fe6f7`

Every added source file belongs to an adopted path. Trial builds and raw materials reside in the external cache. Any subsequent source-group file change requires a fresh build, differential and final measurement.

## Evidence

This group's measurement outputs reside in the external cache. Cache root:

`<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/greatwall/`

- `parent-confirmation.json`: eight results, parameter receipts, module hashes and independent recomputation.
- `freeze.json`: hashes of every group file and source-cleanup record.
- `baseline-build/sign-13.build.json`, `final-build/sign-13.build.json`: input hashes, compiler flags and module hashes for both sides.
- `final-diff-execution.json`, `final-diff.json`, `final-diff.log`: actual differential command, script hashes, log, exit code and parameter results.
- `final/<parameter>/receipt.json`: three paired batches and hashes of raw WALL/CPU samples.
- `profile/`: hotspot stack samples.
