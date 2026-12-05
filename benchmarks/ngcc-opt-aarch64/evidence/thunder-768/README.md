# Thunder-768 AArch64 evidence

Decision: **PROMOTE**. A leaf rotates all 25 state lanes using the exact PHO constants. All other executable reference tokens and the submitted header are preserved. The accepted Thunder512 implementation and configuration remain byte-exact. The selected Thunder-X86 API emits 96 digest bytes and ignores its requested digest width.

Complete API wall mean/median reductions: 10.27% / 9.94%; CPU: 10.33% / 10.00%.

Three paired batches retain 30 wall/CPU samples each. Each sample averages 256 complete hash calls; hash and end_to_end describe the same full call. Actual complete output records reconstruct all 90 public checksums per side.

KAT scope: 4100 complete generated KAT records per side; official submitted vectors not compared.

Ordinary parent O2 builds preserve accepted source bytes, compile flags, exports and dependencies. Parent full API and independent integer checks pass. Exact test counts and sanitizer scope are recorded in the linked receipts.

[Parent review](parent-review.json) | [Ordinary build verification](parent/verified.json) | [Full integer/API records](parent/integer-api.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication](publication.json)

Original proof bytes and source line endings are preserved. Binary identities and secret transcripts retained in cache are recorded in publication.json. artifact-origins.json maps archive files to their sources; manifest.json hashes every file except itself.
