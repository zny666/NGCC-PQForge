# TSUOV (sign-31) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/sign-31/implementation.json)

The published implementation uses dot4 assembly for prime-field products. TSUOV_256 and TSUOV_512 add blocked multi-column products and NEON row updates modulo 31, reducing repeated loads, calls and scalar reductions in matrix operations and LU elimination. Their auxiliary hash and random-number wrappers use scalar and eight-lane SM3 kernels. The configuration requires FEAT_SHA3 and FEAT_DotProd. TSUOV_128 retains its published source and override recipe.

| Parameter | End-to-end mean speedup | Median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| TSUOV_256 | 1.199× | 1.147× | 9 |
| TSUOV_512 | 1.261× | 1.228× | 9 |

Ratios compare the retained change against the frozen AArch64 implementation adopted at task start. Each end-to-end sample sums keygen, sign and verify. Each side has three batches of three samples with alternating batch order, 56-byte messages and one API thread on Apple M4 Pro/macOS. Ratios use wall time. The CSV directly contains the adopted operation statistics in µs; estimated cycles use an assumed 4.5 GHz.

Directed comparisons cover dot4 length boundaries and input aliasing, SM3/XOF bit boundaries, and random outputs and state. Native scalar-oracle checks cover multi-column matrix products, modulo-31 row updates, in-place updates and LU elimination. The isolated publication build repeats directed comparisons and checks complete API deterministic public outputs against the measured optimized modules.

External cache root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/deep-batch-20261207/`. Measurements: `tsuov/block-v2/confirmation9/TSUOV_256/receipt.json` and `TSUOV_512/receipt.json`. Native checks: `native/tsuov.json`. Publication build/comparisons: `tsuov/publish/build/sign-31.build.json` and `tsuov/publish/directed-diff.json`. Source binding/API checks: `publish-source-bindings.json` and `publish-verification.json`.

Core source SHA-256: TSUOV_256 `419402ebdd8d94330dafc5b337e505f87f51ccdcb265f628f38625d5aac05d3a`; TSUOV_512 `3bbfbd27db3f8edb90afb723f1e778269f602517a47eaaa620b61b78edd9c891`. Combined evidence stays below 100,000 bytes; raw samples and build receipts remain in the external cache.
