# POLARLAC-Light AArch64 evidence

Decision: **HOLD**. Wall mean/median reductions: -2.91% / -0.71%; CPU: -2.40% / 0.00%.

Complete reference APIs use three batches of 30 samples per side. Every wall/CPU sample is retained. end_to_end is the per-sample sum of the three API stage measurements. All public output checksums are reconstructed from actual complete records.

KAT scope: Full generated parity; no official vectors compared.

Independent parent checks include exact keys, secrets, public outputs, DRNG state, cross-library operations, rejection behavior, guards and integer arithmetic oracles. Sanitizer scope and exclusions remain in the sealed report; assembly is uninstrumented.

This experiment is HOLD. Its evidence is archived; source and measured rows are not promoted.

[Sealed report](lane/RESULT.md) | [Parent review](parent-review.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication](publication.json)

Original proof bytes are preserved. Binary identities refer to cache-only artifacts. Complete secret transcripts are retained in parent-tools and parent API JSON. manifest.json hashes every repository evidence file except itself.
