# AArch64 optimization sources

Target: AArch64, the 64-bit execution state used by this host (Apple M4 Pro).
`kem-35/neon/` contains the existing Scloud+ NEON kernels. The AES backend
requires Advanced SIMD and the Arm cryptographic AES extension; CMake uses
`-march=armv8-a+crypto`. Runtime dispatch checks backend availability.

Common algorithm code, scalar controls, parameter sets, KAT inputs and the
PQForge adapter are shared from `../ngcc/kem-35/`. Kernel inputs retain their
original bytes and notices; `upstream.json` records their source and hashes.

New AArch64 implementations belong under their NGCC candidate ID, with
distinct backend directories and explicit required extensions. SVE/SVE2
implementations must declare their own ISA and vector-length requirements.
Performance results retain their measured CPU and environment identity.
