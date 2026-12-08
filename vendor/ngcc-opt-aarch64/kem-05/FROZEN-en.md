# FROZEN

[中文](FROZEN.md)

Freeze type: SOURCE_CANDIDATE / STRICT_STATIC / PARENT_RUNTIME_PENDING.
Candidate: kem-05, BIKE_v2_128 / BIKE_v2_256 / BIKE_v2_512.
Continuation: arun_6b130a9a6c2866494c48ef02; the user explicitly lifted TIMING HOLD.

See `README.md` for source and execution entry points. Verify `pins.sha256` from the repository root.
It covers every candidate file (except the digest file itself), the entire reference tree,
the shared SM3 include closure actually used, the parent builder, candidate Makefile, and KAT digests.
Independent backup pins are retained in this candidate's cache.

This round performed only local file reads, static differentials, source edits, and SHA-256 generation/verification.
Compilation, tests, oracle execution, KAT, timing, Python, commit, push, and CSV writeback were all zero.
After completing formal integrated builds, mathematical/ABI/page/protocol oracles, and full KAT,
the parent task must record its runtime environment, compiler/dependency identities, and results,
then decide whether to accept or time the candidate.

This subtask ends after freezing: no background tasks, proactive runtime execution, or changes to other algorithms
or the parent cache. Pending validation remains explicitly recorded; this marker cannot serve as evidence of runtime validation.
