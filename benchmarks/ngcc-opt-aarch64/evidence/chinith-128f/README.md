# sm4th_em_d2_128f_loose AArch64 evidence

Decision: **PROMOTE**. The GF256 inverse uses a fixed polynomial0x1f5 instruction chain. Original headers and field operations retain their exact accepted bytes.

Complete API wall mean/median reductions: 16.37% / 15.84%; CPU: 16.13% / 15.81%.

Three paired batches retain 30 wall/CPU samples each. end_to_end sums complete keygen/sign/verify times for each sample. Actual complete output records reconstruct all 90 public checksums per side.

KAT scope: 100 complete generated KAT records per side; official vectors not compared.

Ordinary parent O2 builds preserve accepted source bytes, compile flags, exports and dependencies. Parent full API and independent integer checks pass. Exact test counts and sanitizer scope are recorded in the linked receipts.

[Parent review](parent-review.json) | [Ordinary build verification](parent/verified.json) | [Full integer/API records](parent/integer-api.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication](publication.json)

Original proof bytes and source line endings are preserved. Binary identities and secret transcripts retained in cache are recorded in publication.json. artifact-origins.json maps archive files to their sources; manifest.json hashes every file except itself.
