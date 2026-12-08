# x86_64 optimization sources

[中文](README.md)

See the [complete index](../CANDIDATES-en.md) for candidate IDs and algorithm names. The `kem-35/avx2/` directory contains **Scloud+**, whose baseline is in [ngcc/kem-35](../ngcc/kem-35).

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
