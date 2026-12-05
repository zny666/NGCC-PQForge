# yuanyang-512 AArch64 evidence

Decision: **PROMOTE**. Wall mean/median reductions: 1.64% / 2.12%; CPU: 1.57% / 2.40%.

Complete reference APIs use three batches of 30 samples per side. Every wall/CPU sample is retained. end_to_end is the per-sample sum of the three API stage measurements. All public output checksums are reconstructed from actual complete records.

KAT scope: 100 generated full records exactly equal; frozen official strict manifest matches first10 only.

Independent parent checks include exact keys, secrets, public outputs, DRNG state, cross-library operations, rejection behavior, guards and integer arithmetic oracles. Sanitizer scope and exclusions remain in the sealed report; assembly is uninstrumented.

Ordinary parent O2 rebuild preserves exact accepted source bytes, flags, exports and dependencies and passes full API/integer checks.

[Sealed report](lane/RESULT.md) | [Parent review](parent-review.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication](publication.json)

Original proof bytes are preserved. Binary identities refer to cache-only artifacts. Complete secret transcripts are retained in parent-tools and parent API JSON. manifest.json hashes every repository evidence file except itself.
