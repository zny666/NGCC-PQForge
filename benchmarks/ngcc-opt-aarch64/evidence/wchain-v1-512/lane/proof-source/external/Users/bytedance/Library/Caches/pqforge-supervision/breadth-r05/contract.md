# Supervised breadth batch r05

All r04 lanes are complete and parent publication is verified and pushed.
Actual clean HEAD, reference hashes and current table are frozen in baseline.json.
Continue sharing `/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget/budget.py`;
there is one four-slot allocation, jobs=1 and one math thread per module.
No exclusive timing rerun, duplicate assignments, active-log or process polling.

Assignments to consider:

* hash-30: ZC-DM-1280-512
* hash-31: ZC-DMC-1280-512
* hash-32: ZC-EDMC-1280-512
* hash-34: WChain-V1-512

Each is reference PASS and absent from the published AArch64 comparison table.
Create isolated installed Reference_Implementation and true AArch64_Assembly
candidate projects from the frozen HEAD; inspect exact Makefile and module
metadata before using any runner. Parent alone applies, publishes and pushes.
Each assigned parameter permits at most two small arithmetic approaches.

ZC implementations select their portable ZuD1280 source through
`src/<parameter>/../../../lib/low/ZuD-1280/plain/ZuD1280-plain.c`.
The full permutation ordering and twelve round constants must be preserved;
the reference comments contain historical descriptions that differ from actual
code. Build a genuine .S permutation or small arithmetic kernel and preserve
all other API bodies and bytewise utility semantics. Do not change domain,
padding or specification/mode behavior. hash-31 and hash-32 have prior reference
verification/reproduction files; these remain unchanged. Review actual source,
including dependencies reached by relative includes.

WChain's ordinary build uses WCHAIN_NO_MAIN and WCHAIN_DISABLE_SIMD, with
CryptHash_AlgorithmInstance.c, drng.c and wchain_c.c. Keep these contracts.
Prefer a narrow scalar assembly rotation/S-box/mixing kernel after inspecting
the actual compress path. Preserve input/output alias and byte-offset behavior.

Generate at least 100 complete KAT records per side and compare exact bytes.
Clearly identify generated parity and any actual official-vector validation.
Cover actual supported bit and squeeze edges, return codes, guarded output
allocations, input bytes and post-operation DRNG. Include an independent
arithmetic oracle. Sanitizers describe the actual harness scope.

Use the frozen complete API speed-cpu runner with 30 samples x 3 paired batches
per side, 56 message bytes, and initially 256 internal complete hash calls per
sample. Preserve native wall/CPU batch elapsed times and normalized values,
full checksums and identical repetition count on both sides. Require wall mean
and median reductions >=1%, plus positive CPU mean and median reductions.
Retain all samples and do not repeat formal timing exclusively.

Seal result.json, RESULT.md, promotion.patch, complete selected source closure,
source manifest, external dependency identities, flags, libraries, ordinary
build receipts, all commands/exits/full outputs and raw samples. PROMOTE needs
parent source, timing, correctness and ordinary-build review. HOLD ends that
direction and moves to another uncovered candidate. Add only new measured hash
and end_to_end rows to the single comparison table, preserving prior rows and
all reference bytes. Keep raw evidence and receipts in repo, binaries in cache.
Do not describe native allocation/concurrency in repository documentation.
