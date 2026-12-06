# Prepared contract for new hash coverage

The prior four KEM agents have completed. This batch uses the same shared
four-slot native allocation. Do not create another allocation or duplicate lanes.

Preferred four lanes: Vedak-512 (`hash-27`), XRH-1-512 (`hash-28`),
XRH-2-512 (`hash-29`), Thunder-512 (`hash-33`).
Parent has frozen the actual repository HEAD and table in baseline.json.
Existing reference status records pass; these are historical evidence, not
candidate parity or new performance results.

Use the r03 four-slot budget and ordinary O2 builder, jobs=1, thread counts=1.
No new budget, nesting, active-log polling or unrelated candidate edits.
At most two small arithmetic approaches per assigned parameter.
Parent alone applies, publishes, commits and pushes.

These are first overlays. Create frozen installed reference and candidate
projects from the pinned HEAD; build the reference through its ordinary
reference rules and candidate through `tools/arm_optimization.py build`.
Inspect actual build-selection source paths and module metadata. Never
mislabel a reference module as `AArch64_Assembly` for convenience.
Only the assigned parameter belongs in the new overlay mapping.
Bind full selected source/dependency closure, flags, exports/imports,
normal build receipts, complete source snapshots and runner identities.

Preserve full permutation, bit-length handling, padding, requested output
length, digest bytes, return codes, DRNG behavior and defined input contracts.
Never fix a specification/mode issue as part of a performance optimization.
Inspect APIs before attempting NULL, negative length or physically short
allocation cases. Use valid full allocations and byte/bit boundary inputs.

Generate at least 100 complete KAT records per side and compare exact files.
Inspect actual KAT invocation and vector format. State generated parity versus
official submitted-vector checks accurately. Include exact digest parity for
zero bits, byte tails 1..7, block/rate edges, multiple blocks and output squeeze
edges supported by the existing API. Guard input/output buffers, inspect
alias/alignment contract, and bind independent arithmetic oracle results.
Sanitizer claims must identify the actual code/harness scope.

The frozen complete API runner supports
`speed-cpu module samples output.json 56 [hash_repetitions]`.
Inspect its actual sources and native hash batch schema before reuse.
Start with 256 internal complete hash calls per measured sample to resolve
short calls; use the same repetition count on both sides and all batches.
Keep 30 samples x 3 paired batches per side with all native raw batch elapsed
wall/CPU times, normalized durations and full output checksums.
Require at least 1% complete API wall median AND mean reduction, with positive
CPU median and mean evidence. No exclusive formal rerun.
The parent `review_hash_samples.py` independently recomputes all statistics.

PROMOTE requires minimal `promotion.patch`, `RESULT.md`, `result.json`,
sealed proof/source manifest, all raw timings and command/exit artifacts.
HOLD is acceptable; stop that direction and select the next breadth target.
Publication adds only genuinely measured new hash and end-to-end rows to the
single optimization comparison CSV; preserve all existing rows and reference
bytes. Keep raw data and review evidence in the repository; binaries/full
archives remain in cache. Do not place concurrency descriptions in repo docs.
