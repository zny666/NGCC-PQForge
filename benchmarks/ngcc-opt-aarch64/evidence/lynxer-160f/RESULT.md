# PROMOTE: Lynxer-160f

Baseline: `5e5bbf74b7e136b780136d93e1b3cdfbd1033b61`; sign-14 / Lynxer-160f only; one approach.
Parameter-local PMULL replaces `bf160_mul` and `bf160_mul_64`, preserving
the exact reference source for all other field functions. Installed SM3 glue
and assembly are unchanged. Ordinary -O2 / jobs1 / shared FOUR admission.

## Observed Qualification

- 26,605 independent convolution/long-division oracle cases per multiplier
  per side, including 25,600 monomial pairs, noncanonical padding, boundaries,
  by-value assignment aliases and one guarded page.
- Eight API seeds; eight exact key pairs; 16 exact signatures;
  32 cross-verifications; 216 rejections; exact failure codes and
  post-failure DRNG consumption; output guards pass.
- Exact complete 100-record KAT file parity across both sides.
  No official submission KAT comparison claimed.
- Export sets identical; reference-renamed functions remain static.
  PMULL instructions observed in both replacement functions.

## Complete API Timing

Paired 30 samples x 3 batches per side; 56-byte messages; identical original
48-byte sample-index seed schedule; every output checksum matches.
E2E is the keygen + sign + verify sum for each actual sample.

| Clock | Installed Median / Mean (ms) | Candidate Median / Mean (ms) | Reduction Median / Mean |
|---|---:|---:|---:|
| Wall | 104.898396 / 105.268064 | 102.405229 / 102.910984 | 2.3767% / 2.2391% |
| CPU | 104.642000 / 104.806967 | 102.052500 / 102.385867 | 2.4746% / 2.3101% |

All 180 formal samples retained, including large scheduler samples.
Raw data, per-operation mean/median/P95/max/stdev and independently recomputed
per-sample E2E statistics are bound in result.json and formal/summary.json.
PROMOTE meets the supervised >=1% median AND mean E2E threshold with CPU
support; this is incremental against the installed optimization.

## Parent Handoff

`promotion.patch` is apply_patch-compatible: one local wrapper and one
Lynxer-160f replacement mapping, plus the PMULL feature admission guard.
The guard is candidate-global because the existing builder feature schema
is global; no other parameter source mapping changes.

`result.json` binds HEAD, candidate/SM3 dependencies, expanded mappings,
normalized flags, runner and harness hashes, libraries, raw timing hashes,
and exact command/exit receipts. `source-manifest.json` seals all artifacts.
`reference-source/` preserves exact inspected reference and harness sources.
Initial failed-build evidence was relocated and explicitly mapped; the smoke
schema assertion failure and its successful completed sample remain retained.

Native AArch64 macOS only. Reference algorithm/security limitations,
allocations, failures and bounds contracts are unchanged. No repository
files edited, no publication, no CSV rows changed. Parent reviews and applies.
