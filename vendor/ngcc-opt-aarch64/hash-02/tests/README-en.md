# AXIS Assembly Evidence

[中文](README.md)

All three parameters use NEON Boolean S-box/update tapes and a SWAR/TBL
transpose of the circular finalization constant stream. Constant extraction
supports arbitrary offsets and unsigned counter wraparound.

All parameters passed full strict-manifest KAT, 2,560 kernel cases, and 3,096
public-API differential cases each. Tests include all 1536 constant-stream
offsets, randomized update tapes, every 64-bit boundary through 4096 bits,
partial bytes, unaligned buffers, output canaries, and input/output overlap.
Overlap results match the reference. The reference itself differs from
nonoverlapping hashing in 621 tested cases per parameter; that existing API
behavior is retained and recorded separately in the differential receipt.

Latest paired 56-byte exploratory wall-median gains: 512 **3.548x**,
768 **3.448x**, 1024 **3.675x**. Each uses 90 samples in three alternating
baseline/assembly batches on the local M4 Pro, unpinned, one measurement worker.
Other agents were active; qualification remains with the parent coordinator.

Evidence root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`.
Current receipts: `v3/build02/hash-02.build.json`; tests: `v3/test02/verification.json`;
raw/KAT results: `v3/evidence/hash-02`. All three iterations are retained.
Complete archive: `archive/evidence.tar.gz`, with checksums in `archive/archive.json`.

Run `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`
with Python 3. Keep generated artifacts outside the repository.
