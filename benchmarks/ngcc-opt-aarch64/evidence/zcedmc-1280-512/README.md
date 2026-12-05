# ZC-EDMC-1280-512 AArch64 evidence

Decision: **PROMOTE**. Wall mean/median reductions: 13.03% / 13.87%; CPU: 12.59% / 13.73%.

Complete hash API measurements use 56-byte messages, 256 calls per sample and 90 retained samples per side. Hash and end_to_end describe the same complete operation. Raw wall/CPU elapsed times, output checksums, full generated KATs and source/dependency identities are archived.

Independent parent integer digest and guarded API checks passed on both sealed libraries. Generated KAT parity is exact; submitted official vectors were not compared. Sanitizer scope and exclusions are retained in the sealed report; assembly is uninstrumented.

Parent ordinary O2 rebuild preserves exact accepted overlay bytes, flags, exports and dependencies and passes independent API/integer checks.

[Sealed report](lane/RESULT.md) | [Parent review](parent-review.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication binding](publication.json)

Original proof bytes are preserved. Binary identities refer to cache-only artifacts. manifest.json seals all repository evidence except itself.
