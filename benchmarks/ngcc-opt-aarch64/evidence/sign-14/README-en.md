# Lynxer (sign-14) Optimization Evidence

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lynxer-160f | 2.99x | 9 |
| Lynxer-160s | 2.72x | 9 |
| Lynxer-256f | 4.11x | 9 |
| Lynxer-256s | 3.92x | 9 |
| Lynxer-384f | 1.46x | 9 |
| Lynxer-384s | 1.12x | 9 |
| Lynxer-512f | 5.76x | 9 |
| Lynxer-512s | 1.33x | 9 |

In the adoption evaluation, all eight parameters met **>=1.5x end-to-end WALL mean and median** against the frozen task-start optimized AArch64 implementation; the table above instead uses the unoptimized reference.

## Final Results

| Parameter | WALL Mean Speedup | WALL Median Speedup |
| --- | ---: | ---: |
| Lynxer-160f | 14.2231x | 13.1890x |
| Lynxer-160s | 17.8768x | 17.1532x |
| Lynxer-256f | 18.7366x | 18.5586x |
| Lynxer-256s | 22.8920x | 22.4257x |
| Lynxer-384f | 6.6767x | 6.7848x |
| Lynxer-384s | 6.8649x | 7.2245x |
| Lynxer-512f | 5.7475x | 5.3617x |
| Lynxer-512s | 2.4926x | 2.5782x |

End-to-end is the sum of keygen, sign and verify for each case. Every parameter uses three alternating-order batches of three pairs, nine measurements per side, and a 56-byte message. The original frozen optimized modules are the denominator. These results measure the combined changes below.

## Implementation

- **Fields:** PMULL replaces software `poly64_mul` beneath the original Karatsuba and reduction code. GF(2^64) uses two polynomial folds. GF(2^160) uses six carryless products for full multiplication and three for a 64-bit factor, including the already-optimized 160f. The original field polynomials, limb order, top masks and serialized bytes are retained. Squaring follows the same verified multiplication path.
- **Commitment and VOLE cipher:** sampled 160f stacks showed software AES MixColumns/`bf8_mul` in PRG, commitment and reconstruction. AES-192/256 rounds use AESE/AESMC with the original round keys. Wide Rijndael retains its row map and uses direct `xtime` MixColumns. SHACAL-2 uses SHA-256 round instructions without feed-forward. Original key expansion, cached-key behavior and public wrappers remain.
- **Matrix stream:** sampled 512f stacks concentrated in matrix bitstream generation and SM3. Each 256-byte reference squeeze regenerated the entire preceding XOF output. A matrix-local range squeeze computes only the required digest counters, preserving the original stream and matrix sampler order. This also accelerates keygen.
- The existing SM3 assembly and shared kernels remain unchanged. Requirements: `FEAT_SHA3`, `FEAT_PMULL`, `FEAT_AES`, `FEAT_SHA256`.

All eight recipes replace their parameter-local `fields.c`, `enc.c`, `lynx_matrices.c`, `auxfunc.c` and `drng.c`. Four group-local helper headers implement the changes. Source selection: [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-14/implementation.json).

## Validation and Reproduction

The complete 62-file group was audited for unused trials, frozen, rebuilt through `TASK/task_tools.py build`, and then tested and measured without further group changes.

The final targeted differential passed for every module: 1,026 field/cipher trials including multiply, square, 64-bit and mixed-width factors and in-place cipher output; 14,168 XOF range/boundary cases; 12 complete matrix/constants cases. Paired built-in validation checks the exact module, parameter, operation set and public case checksums. Only these focused differentials and built-in checks were run.

Apple M4 Pro, arm64, macOS; single-threaded serial runs, without hard affinity. Build flags include `-O2 -fPIC -fwrapv -fno-strict-aliasing -march=armv8.4-a+crypto+sha3`. All builds, native checks and benchmarks use `python3 tools/quiet_command.py --cores 4 --duty 1 -- CMD`.

External evidence cache: `<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/lynxer/`.
Files: `freeze.json`, `baseline-build/sign-14.build.json`, `final-build/sign-14.build.json`, `final-build/mathdiff.json`, `final/<parameter>/receipt.json`, `parent-confirmation.json`, `STATUS.json`.

Group SHA-256: `f1509296fc14faaf4b7b17a5c91eae0718364065bce960c779e0f7797b5ddf5d`. Parent confirmation binds all source/build/module and raw-receipt hashes and independently recomputes both WALL ratios. The task collector runs unchanged; its CSV write handles are redirected to memory. Reference/shared files were left unchanged.
