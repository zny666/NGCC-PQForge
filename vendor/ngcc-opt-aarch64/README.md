# AArch64 optimization sources

候选编号与算法名称见 [完整索引](../CANDIDATES.md)。本目录的 `kem-35` 对应 **Scloud+**，其基线在 [ngcc/kem-35](../ngcc/kem-35/)。

Target: AArch64, the 64-bit execution state used by this host (Apple M4 Pro).
Each candidate holds an `implementation.json` with its overrides, assembly and
glue sources. The legacy Scloud+ `neon/` kernels were retired when the
candidate moved to this layout; until a unified overlay is added, Scloud+ is
built from its scalar backend only.

Common algorithm code, scalar controls, parameter sets, KAT inputs and the
PQForge adapter are shared from `../ngcc/kem-35/`. `upstream.json` records the
remaining imported inputs and their hashes.

New AArch64 implementations belong under their NGCC candidate ID, with
distinct backend directories and explicit required extensions. SVE/SVE2
implementations must declare their own ISA and vector-length requirements.
Performance results retain their measured CPU and environment identity.
