# Cuishen Assembly Evidence

All three parameters use fused OCTARX scheduling and two-lane NEON encryption
of the top/bottom paths. The full 64 rounds share one schedule, with no
materialized round-key buffer. Eight-round register renaming eliminates
message-word shuffles. Reference padding, counters, and feed-forward remain
in glue.

All parameters passed full strict-manifest KAT, 1,024 kernel cases, and 3,096
public-API differential cases each. Independent reference encryptions check
both fused outputs, including in-place outputs and random keys/counters.
Public tests cover every 64-bit boundary through 4096 bits, partial bytes,
unaligned buffers, output canaries, and overlapping buffers.

Latest paired 56-byte exploratory wall-median gains: 512 **1.297x**,
768 **1.365x**, 1024 **1.416x**. All remain below the 2.5x requirement.
Each uses 90 samples in three alternating baseline/assembly batches on the
local M4 Pro, unpinned, one measurement worker. Other agents were active;
qualification remains with the parent coordinator.

Evidence root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`.
Current receipts: `v3/build06/hash-06.build.json`; tests: `v3/test06/verification.json`;
raw/KAT results: `v3/evidence/hash-06`. All three iterations are retained.
Complete archive: `archive/evidence.tar.gz`, with checksums in `archive/archive.json`.

Run `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`
with Python 3. Keep generated artifacts outside the repository.
