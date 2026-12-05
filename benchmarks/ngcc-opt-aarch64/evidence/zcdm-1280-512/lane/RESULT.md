# ZC-DM-1280-512 AArch64 Overlay

Decision: PROMOTE, pending parent source, correctness and ordinary-build review.
Target: hash-30 / ZC-DM-1280-512 only. Frozen HEAD: `fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73`.
One arithmetic approach: register-resident scalar twelve-round `.S` leaf.

## Preservation

Only the portable twelve-round definition is replaced. CryptHash, DRNG, headers,
byte utilities, Nrounds and six-round code remain byte-identical. Actual ordering
is iota/chi/rho/theta/rho with all twelve constants. DM full-state feedforward,
MSB-first suffix/padding, runtime 512/768/1024 acceptance and squeeze are preserved.
The overlay metadata exposes only ZC-DM-1280-512. No specification repairs.
The leaf uses an aligned 80-byte stack frame, preserves x19-x28 and avoids x18.

## Correctness

Exact generated KAT parity: 4097 complete records plus three large
message records. NOKAT/exit 2 indicates no official-vector comparison.
Parent guarded API: 3712 exact paired checks, including input
immutability, valid bit/rate/squeeze edges, return codes and post-operation DRNG.
Independent matrix/bit-stream oracle: 2282 permutation,
352 Nrounds and 240 complete hash cases.
ASAN/UBSAN: 228904 complete API and 13041 byte-utility cases per side.
Assembly is not sanitizer-instrumented. Explicit guards cover output and state
boundaries. ABI: 1000 calls per side check x19-x29, d8-d15 low64 and SP.

## Performance

One frozen complete API series: 30 samples x 3 paired batches, alternating
installed/candidate, candidate/installed, installed/candidate. Each sample contains
256 complete calls with 56 message bytes. No formal retiming.
Wall mean: 0.190737109 -> 0.160391493 us
(15.909655% reduction).
Wall median: 0.186849609 -> 0.159667969 us
(14.547336% reduction).
CPU mean/median reductions: 15.426130% /
14.285714%.
The hash and end_to_end rows describe the same complete hash API scope.
Raw batch elapsed values, normalized wall/CPU samples and full checksum binding
are retained. Single-thread native measurements without hard CPU affinity.

## Evidence

`result.json` schema 1 binds decision, correctness, libraries and performance.
`source-manifest.json` records selected source/dependency snapshots, ordinary O2
flags, API/module metadata, ABI and frozen harness provenance.
`proof-manifest.json` and `FINAL-BINDING.json` seal evidence bytes.
`commands.json` indexes commands, exits and full outputs; ordinary build receipts
and actual CMake install are retained. `promotion.patch` adds only overlay source.
Full projects, archive and binaries remain in cache. Main repository unchanged
by this lane; parent alone applies, commits and pushes.
