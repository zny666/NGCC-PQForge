# Vedak-768 AArch64 Breadth r07

Status: PROMOTE; parent independently reviews and publishes. Cache only.
Frozen repository HEAD: `4f156b94f28e084ef9743221d6cebae42c5f70f2`. Candidate: hash-27 / Vedak-768.
One arithmetic approach and one formal sequence; no retiming.

## Scope

Only apply_S in the new Vedak-768 override is replaced by the new hidden
pqf_vedak768_sbox leaf. The same 256 byte table factors into two 16-entry
nibble lookups as in accepted Vedak-512. Exactly 20 consecutive 16-byte
blocks are loaded/stored, only x0-x2 and v0-v3 used, no stack or calls.
All other normalized reference C text is unchanged. Existing Vedak-512
source/assembly bytes, global assembly entry, required features and 512
override entries are preserved exactly. New assembly is selected through
the 768 add entry; the builder also compiles the unchanged global 512 leaf.

## Build And Installation

Reference: unmodified tools/build_ngcc.py, jobs1/workers1, ordinary O2.
Its actual module was staged into the selected unmodified project CMake
tree after the core targets were built, then installed by real cmake --install.
Measured, staged and CMake-installed reference SHA-256 values are identical
and bound in install-binding.json. No second reference rebuild or retime.
Candidate: unchanged tools/arm_optimization.py build, ordinary O2/jobs1.
Flags, source snapshots, source commit, selected Makefiles/mapping, module
metadata, exports/imports, disassembly, receipts and dependency closure retained.
An initial CMake executable lookup failure is retained; the existing cached
CMake executable completed configure, core build and installation successfully.

## Complete Hash Timing

The frozen r04 hash runner bytes, sources and original provenance are retained.
Its original 56-byte message and 48-byte sample-index seed schedule are unchanged.
30 samples x 3 paired alternating batches per side, 256 identical complete
pqf_ngcc_hash calls per sample. Hash is the entire E2E operation, not stages.
Seed/setup/checksum/validation are outside the timed region; complete hash
call including locking, padding, absorb, permutation and squeeze is inside.
Raw normalized wall/CPU samples, integer batch durations and full message/digest
checksums are retained. No exclusive rerun.

Wall reduction: mean 38.58914600%, median 37.80784856%.
CPU reduction: mean 38.55492566%, median 37.88063337%.
Required wall mean and median >=1%, CPU mean and median >0: PASS.

## Correctness

4100 complete generated KAT records per side: 4097 short + 3 established
large-message records. Exact full file parity, 768-bit/96-byte digest fields.
Both KAT exits 2 are NOKAT; submitted official vectors were not compared.
1988 established paired exact API checks plus 576 additional paired checks,
all accepted runtime digest sizes 512/768/1024, bit boundaries and offsets
0..15, large inputs through 1048576 bits. Full allocation bytes, guards,
input immutability, return codes and post-hash DRNG bytes are compared.
448 explicit failure-contract records cover invalid/negative lengths,
NULL nonempty input and NULL output failures, and valid NULL empty input.
256 Boolean S-box cases, 4096 guarded assembly offset cases, 128 independent
integer permutation states, two inaccessible-page assembly edges, 18435 dense
candidate hash bitlength/guard cases, and 87 independent complete integer
digest oracle cases through 65536 bits. Normal and ASAN/UBSAN runs passed.

## Limits And Sealing

ASAN/UBSAN instruments oracle/included candidate C, not assembly or dynamically
loaded ordinary modules. Guards and inaccessible pages bound assembly accesses.
No forced allocation failure, overflowing length or physically short allocations.
No security/specification repair, parameter/domain/padding/DRNG changes.
Single-threaded shared existing FOUR-slot admission; no new allocation.
OS-backed libSystem identity is bound by load commands and OS/host records;
file-backed SDK/tool/runtime dependencies are snapshotted and hashed.
promotion.patch adds only the 768 C override and leaf plus its config entries.
result.json, source/proof manifests, REPORT.md/RESULT.md and FINAL-BINDING.json
bind the exact files. Final verification and sealing stdout/exit are external
completion receipts to avoid self-referential hashes. Main repository was not
edited, no agent spawned, no commit/push or publication performed.
