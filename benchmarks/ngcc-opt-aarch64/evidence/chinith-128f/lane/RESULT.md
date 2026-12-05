# sign-05 / sm4th_em_d2_128f_loose: PROMOTE

Frozen HEAD `4f156b94f28e084ef9743221d6cebae42c5f70f2`. One narrow scalar AArch64 GF8 inverse approach; ordinary reference O2 build and real install, candidate unchanged arm_optimization builder. Only assigned parameter selected. One formal 30x3 paired sequence per side, 56-byte messages and original 48-byte seeds.

E2E wall mean reduction 16.365998%, median 15.844953%; CPU mean 16.126704%, median 15.807641%. All 90 samples per side retained, no filtering or retest.

Actual installed reference profile identified bf8_inv_sm4 as dominant, not speculative VOLE bulk arithmetic. Kernel preserves polynomial0x1f5 and the original exponent254 chain; fixed linear square and unrolled multiply, no tables/memory/crypto extension/callee-saved registers. All other fields.c bytes are exact except the unused reference inverse symbol rename. DNDEBUG, SM4_SBOX_TABLE, params/domains/witness/DRNG and API rejection code are unchanged.

Correctness: 100 full generated KAT records per side (1113084 bytes, exact); pk32/sk32/sig4932 exact bytes and lengths; 16 direct cases across message lengths0..1024, offsets1..16, guards/input immutability/cross verification; 255 failures, 12 actual rejected keygen draws; exact post-operation DRNG and next64 with keygen draw replay/sign384. Independent exhaustive inverse search over all256 bytes via carryless product and polynomial long division, repeated under ASan/UBSan.

Artifacts: promotion.patch and exact patch replay; source-manifest.json dependency/SDK/tool/builder identities; install and source receipts; all formal wall/CPU samples and public checksums; raw stdout/stderr/argv/exits. FINAL-BINDING.json binds final result and all proof files. Parent independently audits and publishes; lane does not modify main or commit/push.

## Limitations

- Generated KAT parity, not official submitted vector comparison (NOKAT).
- ASan/UBSan covers only the independent C oracle harness; .S and complete API libraries are uninstrumented. Kernel has no memory access.
- DRNG rejection consumption/state/next64 tested; no artificial random-provider failure injection.
- Leaf ABI statically audited from source and archived disassembly; no dynamic callee-register sentinel probe.
- macOS libSystem shared-cache bytes not copied; SDK/OS/load identities retained.
- Initial unchanged builder metadata check_output raw stdout was consumed; parsed host receipt and raw metadata-only re-expansion retained.
- Dependency bookkeeping failures retained; successful native dependency commands reused without build or timing rerun.
- Patch-check dispatcher collision and initial auxfunc.h CRLF-normalizing patch replay failure retained; final byte-preserving patch replay is exact.
