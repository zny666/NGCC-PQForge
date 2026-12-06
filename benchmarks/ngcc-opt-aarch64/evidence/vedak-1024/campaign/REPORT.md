# Vedak-1024 AArch64 Breadth r09

Status: PROMOTE; parent independently reviews and publishes. Cache only.
Frozen repository HEAD: `ea101dff75507ee7dc2584d5d7c6372eac425ceb`. Candidate: hash-27 / Vedak-1024.
One arithmetic approach and one formal sequence; no retiming.
Frozen assembly CSV has 2076 records; SUP's inherited table_rows field is 2054.

## Scope

Only apply_S in the new Vedak-1024 override is replaced by the new hidden
pqf_vedak1024_sbox leaf. The same 256 byte table factors into two 16-entry
nibble lookups as in accepted Vedak-512. Exactly 20 consecutive 16-byte
blocks are loaded/stored, only x0-x2 and v0-v3 used, no stack or calls.
All other normalized reference C text is unchanged. Existing Vedak-512
source/assembly bytes, global assembly entry, required features and 512
override entries and all Vedak-768 source/config bytes are preserved exactly.
New assembly is selected through the 1024 add entry; the builder also compiles
the unchanged global 512 leaf.
The state IV is 40 zero words; 40 rounds. Runtime digest sizes remain
512/768/1024 bits. The 1024-bit rate is 512 bits, with one additional
squeeze permutation after absorbing. All 26532 reference vendor files
match the archive on both sides.

## Build And Installation

Reference: unmodified tools/build_ngcc.py, jobs1/workers1, ordinary O2.
Its actual module was staged into the selected unmodified project CMake
tree after the core targets were built, then installed by real cmake --install.
Measured, staged and CMake-installed reference SHA-256 values are identical
and bound in install-binding.json. No second reference rebuild or retime.
Candidate: unchanged tools/arm_optimization.py build, ordinary O2/jobs1.
Flags, source snapshots, source commit, selected Makefiles/mapping, module
metadata, exports/imports, disassembly, receipts and dependency closure retained.
The cached CMake executable completed configure, core build and installation.

## Complete Hash Timing

The frozen r04 hash runner bytes, sources and original provenance are retained.
Its original 56-byte message and 48-byte sample-index seed schedule are unchanged.
30 samples x 3 paired alternating batches per side, 256 identical complete
pqf_ngcc_hash calls per sample. Hash is the entire E2E operation, not stages.
Seed/setup/checksum/validation are outside the timed region; complete hash
call including locking, padding, absorb, permutation and squeeze is inside.
Raw normalized wall/CPU samples, integer batch durations and full message/digest
checksums are retained. No exclusive rerun.
Untimed exact replay retains every one of the 256 full digest outputs per
sample, original messages, checksum-mutated messages, seeds and DRNG probes
in formal-full-binding.json, binding all 90 checksums per side.

Wall reduction: mean 39.91927336%, median 40.88847345%.
CPU reduction: mean 40.30327875%, median 40.86897488%.
Required wall mean and median >=1%, CPU mean and median >0: PASS.

## Correctness

4100 complete generated KAT records per side: 4097 short + 3 established
large-message records. Exact full file parity, 1024-bit/128-byte digest fields.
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
promotion.patch adds only the 1024 C override and leaf plus its config entries.
result.json, source/proof manifests, REPORT.md/RESULT.md and FINAL-BINDING.json
bind the exact files. Final verification and sealing stdout/exit are external
completion receipts to avoid self-referential hashes. Main repository was not
edited, no agent spawned, no commit/push or publication performed.
The full-binding session was lost under disk pressure and its exit is
recorded as unknown. Retained full-output evidence was checked successfully
by recover-binding, which also completed all-vendor preservation.
The archive was losslessly gzip-compressed; no formal timing was repeated.
