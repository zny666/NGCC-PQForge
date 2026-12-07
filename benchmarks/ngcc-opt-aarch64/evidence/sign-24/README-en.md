# Sigurd (sign-24) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/sign-24/implementation.json)

All parameter sets use AArch64 SM3 kernels in auxiliary hashing and random-number generation, with FEAT_SHA3 required by the configuration. Sigurd-512 additionally uses NEON carryless multiplication for polynomial convolution, accumulates unreduced GF(2^16) products and reduces once after accumulation. Vectorized Reed–Solomon encoding and public-state construction reduce scalar loops and repeated field reductions. The Sigurd-512 recipe adds `sig_core.c` and `rsencode.c`; these use shared `glue/gf16_neon.h`. Sigurd-128 and Sigurd-256 retain their published sources and override recipes.

| Parameter | End-to-end mean speedup | Median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| Sigurd-512 | 1.073× | 1.053× | 9 |

Ratios compare the retained change against the frozen AArch64 implementation adopted at task start. Each end-to-end sample sums keygen, sign and verify. Each side has three batches of three samples with alternating batch order, 56-byte messages and one API thread on Apple M4 Pro/macOS. Ratios use wall time. The CSV directly contains adopted operation statistics in µs; estimated cycles use an assumed 4.5 GHz.

Native checks compare 256 deferred-convolution cases against scalar finite-field multiplication. Directed comparisons cover 35 Reed–Solomon lane/length combinations and three public-state constructions with byte-for-byte output checks. The isolated publication build repeats directed comparisons and checks complete API deterministic public outputs against the measured optimized module.

External cache root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/deep-batch-20261207/`. Measurement: `sigurd/deferred-v1/confirmation9/Sigurd-512/receipt.json`. Native checks: `native/sigurd.json`. Publication build/comparisons: `sigurd/publish/build/sign-24.build.json` and `sigurd/publish/directed-diff.json`. Source binding/API checks: `publish-source-bindings.json` and `publish-verification.json`. Combined evidence stays below 100,000 bytes; raw samples and build receipts remain in the external cache.
