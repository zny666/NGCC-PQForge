# AFS-TrEDM Assembly Evidence

[中文](README.md)

The three parameter modules use the native ARX S-box and expanded GF(32)
Cauchy MDS XOR networks. The nonlinear layer processes four lanes with NEON.
Public round constants are derived once in the source; rounds beyond the
24-round table retain the original SplitMix64 derivation.

All parameters passed full strict-manifest KAT, 4,653 kernel cases, and 3,096
public-API differential cases each. Tests cover every 64-bit boundary through
4096 bits, partial bytes, unaligned buffers, output canaries, overlap, all six
linear directions, and round-range wraparound.

Latest paired 56-byte exploratory wall-median gains: 512 **2.999x**,
768 **3.219x**, 1024 **3.521x**. Each uses 90 samples in three alternating
baseline/assembly batches on the local M4 Pro, unpinned, one measurement worker.
Other agents were active; qualification remains with the parent coordinator.

Evidence root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`.
Current receipts: `v3/build01/hash-01.build.json`; tests: `v3/test01/verification.json`;
raw/KAT results: `v3/evidence/hash-01`. Iterations `v1`, `v2`, and `v3` are retained.
Complete archive: `archive/evidence.tar.gz`, with checksums in `archive/archive.json`.

Run `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`
from the candidate overlay directory with Python 3. Build outputs and test artifacts belong outside
the repository. The frozen baseline is read-only throughout.
