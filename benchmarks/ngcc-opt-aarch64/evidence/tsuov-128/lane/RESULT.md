# sign-31 / TSUOV_128: PROMOTE

Frozen project HEAD `fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73`. One NEON four-dot-product leaf approach; one formal sequence, 30 samples x three paired batches per side. O2 builds, jobs=1, maththreads=1, shared existing budget.

E2E wall mean reduction 8.091976%, median 7.696648%; CPU mean 8.109131%, median 7.714286%. E2E is sum of actual keygen/sign/verify for each sample; no filtering or retest.

Kernel: unsigned-byte products widen to 16 bits, accumulate into 32 bits and reduce horizontally; scalar tail. All input planes may alias; output is a local nonoverlapping four-word buffer. uint32 wrap is preserved. C q31 reductions, layout, padding, signature encoding, seeds and rejection remain unchanged. The sequential alias semantics of phi_t2_q31_planar are untouched. Hot callsites are MATRIX_mul_MATRIX and VECTOR_mul_MATRIX; KeyGen calls the kernel 16592 times at padded length64.

Evidence: 100 complete generated KAT records per side (455284 bytes, exact); 16 direct API cases, 47 actual verify rejections; full pk779/sk32/sig896 bytes and lengths, offsets1..16, guards, immutable inputs, cross verification, ignored-length behavior. Exact post-operation DRNG state and next64 bytes, keygen2/sign3 draw replay. Independent uint64 arithmetic oracle: 131460 cases, repeated under ASan/UBSan, includes full byte and field range, scalar tails, aliases, wrap and protected boundaries.

Ordinary reference CMake O2 configure/build/install passed; installed bytes equal built library. Candidate unchanged arm_optimization builder passed and input snapshots/hash receipts match. Source/SDK dependencies, tools, runner source and library identities are bound in source-manifest.json; raw samples and full command outputs remain in this lane. promotion.patch contains only this parameter's new assembly overlay. Parent alone reviews and publishes.

## Limitations

- No submitted official KAT vectors compared (NOKAT).
- ASan/UBSan instrument oracle C only; assembly and full API libraries are not instrumented. Protected pages cover assembly read boundaries.
- No allocation-failure injection into DRNG; actual verification rejection and its post-operation DRNG state/next64 bytes are tested.
- ABI caller-save and leaf behavior statically audited from .S and disassembly; no dynamic register sentinel probe.
- macOS libSystem shared-cache bytes not separately copied; OS/SDK/load identities retained.
- The first unsuccessful configure launch has no exit receipt; later configure-r1 captures missing-cmake error and configure-r2/build/install all pass.
