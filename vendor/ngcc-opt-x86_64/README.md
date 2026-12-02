# x86_64 optimization sources

候选编号与算法名称见 [完整索引](../CANDIDATES.md)。本目录的 `kem-35/avx2/` 对应 **Scloud+**，其基线在 [ngcc/kem-35](../ngcc/kem-35/)。

Target: the 64-bit x86 architecture. `kem-35/avx2/` contains the existing
Scloud+ AVX2 kernels. The AES backend requires AVX2, AES-NI, BMI2 and POPCNT,
plus OSXSAVE/XCR0 support for the vector register state. CMake uses
`-mavx2 -mbmi2 -mpopcnt -maes`; runtime dispatch checks these capabilities.

Common algorithm code, scalar controls, parameter sets, KAT inputs and the
PQForge adapter are shared from `../ngcc/kem-35/`. Kernel inputs retain their
original bytes and notices; `upstream.json` records their source and hashes.

New x86_64 implementations belong under their NGCC candidate ID, with distinct
backend directories and explicit required extensions. The directory name
identifies the architecture; each backend defines its instruction requirements.
