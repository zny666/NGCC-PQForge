# CHAMP Assembly Evidence

[中文](README.md)

Both parameters use native UMULH multiplication and carry-exact
pseudo-Mersenne reduction. CHAMP-512 uses a register-only Comba kernel.
Glue retains the reference matrix walk and serialization, uses a Fermat
addition chain, and shares one inversion across four entries with prefix
products. Zero entries remain zero.

Both parameters passed full strict-manifest KAT, 8,290 kernel cases, and 3,096
public-API differential cases each. Modular multiplication is checked against
both the scalar reference and Python integer arithmetic, including canonical
edge values, squaring-style operands, and output/input aliasing. Public tests
include every 64-bit boundary through 4096 bits, partial bytes, unaligned
buffers, output canaries, and overlapping buffers.

Latest paired 56-byte exploratory wall-median gains: 512 **3.839x**,
1024 **5.144x**. Each uses 90 samples in three alternating baseline/assembly
batches on the local M4 Pro, unpinned, one measurement worker. Other agents
were active; qualification remains with the parent coordinator.

Evidence root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`.
Current receipts: `v3/build04/hash-04.build.json`; tests: `v3/test04/verification.json`;
raw/KAT results: `v3/evidence/hash-04`. All three iterations are retained.
Complete archive: `archive/evidence.tar.gz`, with checksums in `archive/archive.json`.

Run `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`
with Python 3. Keep generated artifacts outside the repository.
