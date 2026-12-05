# WChain-V1-512: HOLD

One true scalar AArch64 assembly approach replaces only the injected V1 round.
All remaining C code, 18-round compression schedule, API, padding and DRNG bytes are preserved.
The ordinary shim accepts 512 only; all other requested digest lengths return -1.
The candidate was built by unchanged tools/arm_optimization.py; reference O2 module was installed by real cmake --install.

Complete 56-byte hash calls: 30 samples x 3 paired alternating-order batches per side,
256 calls per sample, raw native wall/CPU elapsed arrays and full output checksums retained.
Wall mean: 0.292574653 -> 0.293559852 us.
Wall reduction mean/median: -0.336734% / -0.056281%.
CPU reduction mean/median: -0.279617% / -1.333333%.
Required wall >=1% both and positive CPU both: HOLD. No formal retiming or second approach.

Correctness: 4097 complete generated KAT records, exact file parity;
1,600 parent guarded API checks; 600 independent bitwise round oracle cases;
240 defined alias/compress-byte-offset parity checks; 41,490 scoped sanitized API cases per side.
Parent independent integer oracle: 150 complete digest checks per side, including bit padding,
1152-bit block boundaries, sigma and finalization.
Full sanitizer output bytes and post-operation DRNG bytes match.

ABI: leaf function, 32-byte aligned stack, x19-x21 saved/restored, x18 untouched;
all source operands loaded before output stores. Scalar ROR/ORN/EOR arithmetic is visible in disassembly.
Selected source and full compiler dependency closure, exact flags, module ABI metadata,
external tool identities, libraries and harness hashes are bound in source-manifest.json.
promotion.patch is a review artifact only; it is not recommended for publication.

- Generated KAT parity only; no official-vector claim.
- Pre-existing unchanged DRNG shift-by-32 UBSan failure retained in attempt-history. Final DRNG scope is ASan-only; hash, shim and harness use ASan+UBSan. Assembly is not sanitizer-instrumented.
- Single-thread timing without hard CPU affinity; exactly one 30x3 paired alternating-order formal collection, 256 full calls per sample.
- No NULL, negative, huge, short-allocation or unsupported API probes.
- HOLD ends this direction; parent alone applies, commits and pushes. Main repository not modified.
