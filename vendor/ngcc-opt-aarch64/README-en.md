# AArch64 optimization sources

[中文](README.md)

See the [complete index](../CANDIDATES-en.md) for candidate IDs and algorithm names. The `kem-35` directory contains **Scloud+**, whose baseline is in [ngcc/kem-35](../ngcc/kem-35).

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
