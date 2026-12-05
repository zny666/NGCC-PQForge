# PROMOTE: sign-29 Tins128

Baseline HEAD: `5e5bbf74b7e136b780136d93e1b3cdfbd1033b61`. One approach, isolated lane only; repository untouched.

Change: `vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/ff_arith.c` / `ff12b_cond_add`: eight-coefficient NEON selector-mask XOR, scalar tail and overlap fallback. Installed GF12 multiplication, SM3, DRNG, parameters, rejection contracts, mapping and flags unchanged. No new exports or imports.

Paired complete API (56 bytes, 30 x 3 per side): wall E2E median gain **19.836%**, mean **19.307%**; CPU median **19.701%**, mean **19.350%**. E2E is each sample's keygen+sign+verify sum; all 90 checksums per side match; every sample retained. Full operation statistics in `stats.json`.

Correctness: exact complete 10-record KAT files per side; six direct API seed/message cases, exact actual pk/sk/signature lengths and bytes, 12 cross-verifications and 58 rejection checks. Independent bit-plane oracle 19,968 cases; sequential overlap/boundary checks 41,839; two NULL/nonpositive checks; canaries pass. ASan+UBSan and UBSan-only oracle runs have explicit main-completion markers.

Limitations: KAT harness reports NOKAT without a supplied official transcript; exact installed/candidate file comparison passes, not official 100-record validation. Full API libraries are not sanitized. Shared four-slot timing is not exclusive. An initial generic fixed-signature-length harness assertion failed and was corrected in the lane; failed command/exit/log receipts retained. The initially silent ASan run is not used as proof.

Bindings: `result.json`, `source-manifest.json`, `final-manifest.json`, `stats.json`, build receipts/source snapshots/expanded mappings under both sides, command/exit/log receipts for all native work, `correctness.json`, frozen KAT/API/oracle and timing sources, and `promotion.patch` (apply_patch-compatible). Parent must review and apply; no publication, repository edits, or CSV changes performed.
