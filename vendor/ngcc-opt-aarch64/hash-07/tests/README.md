# Dragon Assembly Evidence

All six fixed-output parameter modules use the native 25-lane
register-resident permutation, interleaving five independent ARX chains and
fusing rotate/XOR instructions. All 16 rounds and reference sponge/XOF
behavior are retained.

All parameters passed full strict-manifest KAT, 512 kernel cases, and 3,096
public-API differential cases each. Tests cover random/basis permutation
states, every 64-bit boundary through 4096 bits, partial bytes, unaligned
buffers, output canaries, and overlapping buffers.

Latest paired 56-byte exploratory wall-median gains:

| Parameter | Gain |
| --- | ---: |
| Dragon-512 | 1.003x |
| Dragon-768 | 1.126x |
| Dragon-1024 | 0.997x |
| Dragon-XOF-256 | 1.042x |
| Dragon-XOF-384 | 0.979x |
| Dragon-XOF-512 | 1.050x |

All remain below the 2.5x requirement. Each uses 90 samples in three
alternating baseline/assembly batches on the local M4 Pro, unpinned, one
measurement worker. Other agents were active; qualification remains with
the parent coordinator.

Evidence root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`.
Current receipts: `v3/build07/hash-07.build.json`; tests: `v3/test07/verification.json`;
raw/KAT results: `v3/evidence/hash-07`. All three iterations are retained.
Complete archive: `archive/evidence.tar.gz`, with checksums in `archive/archive.json`.

Run `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`
with Python 3. Keep generated artifacts outside the repository.
