# CEDRUSC-512s FORS Prefix Reuse

The optimization reuses the first SM3 block within one synchronous FORS call.
The cache checks the initial state and first-block bytes, falls back for a
changed prefix, and wipes its 100-byte scope at return. Existing private WOTS
code, verification, and SM3 assembly are retained.

[Source mapping](source-mapping.json), [normal-O2 build](build.json),
[repository source hashes](repository-source-hashes.json),
[raw samples](raw-samples.json), [wall and CPU statistics](statistics.json),
and [paired decision](decision.json) bind the completed measurement.
Each side contains 30 samples in each of three batches. End-to-end values sum
keygen, sign, and verify for each sample before aggregation. P95 uses linear
interpolation at 0.95*(N-1); standard deviation uses N-1.

End-to-end installed/candidate speedup is 1.0557256867 by wall mean,
1.0563913233 by wall median, and 1.0590116730 by CPU mean.
The 90 public-output pair checks pass.

[Semantic acceptance](correctness/semantic-acceptance.json) and
[parent review](correctness/semantic-review.json) cover the successful/initialized
defined domain. Cold full-forest PRF is `INDETERMINATE_REFERENCE_UB`;
`fullforest_fault_certification=false`. Initialized failure fixtures retain the
actual leaf for thash. Their allocation observations describe those fixtures;
normal O2 elides the unused scratch allocation. Archived ABI and scoped-lifetime
evidence supports the recorded module and bounded scope. The original shift32
UB audit is distinct from cold-PRF UB.

The source mapping applies to CEDRUSC-512s only. CEDRUSC-512f remains held.
Candidate file bytes are exact. Build defines relocate the reference FORS
include and the installed glue XOF diagnostic filename; logical diagnostic
line numbers are retained. The archived module hash identifies the measured
build, while the repository source hashes identify the promoted mapping.

The promoted repository mapping builds successfully with the normal builder.
Its public export set matches the accepted candidate; the reference FORS signer
and scoped XOF remain local symbols, with only the system library dependency.
A one-sample public API check matches the first accepted candidate checksum.
This build check does not contribute timing samples to the published statistics.
