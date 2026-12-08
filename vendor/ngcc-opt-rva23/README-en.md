# RVA23 optimization sources

[中文](README.md)

This directory stores RISC-V optimization overlays by NGCC candidate ID. See the [complete index](../CANDIDATES-en.md) for IDs, algorithm names, and source locations. Common algorithms, parameters, and adapters reuse `../ngcc/<candidate ID>/`.

Each candidate's `implementation.json` defines parameter coverage, source replacements, assembly inputs, compiler ISA/ABI settings, and required extensions. See [optimization integration](../../docs/en/optimization.md) for build methods.

The measured SpacemiT K3 platform is a RVA23U64 subset with VLEN=256, lacking Zacas, Zabha, and Zicclsm. Verify the actual ISA, toolchain, and kernel requirements when building and publishing. Implementations requiring a fixed vector length must state that dependency.

See [RVA23 optimization performance](../../benchmarks/ngcc-opt-rva23/README-en.md) and the corresponding algorithm evidence for complete results, measurement conditions, and validation scope.
