# AArch64 optimization sources

[中文](README.md)

This directory stores AArch64 optimization sources by NGCC candidate ID. See the [complete index](../CANDIDATES-en.md) for IDs, algorithm names, and source locations.

Each candidate's `implementation.json` defines parameter coverage, assembly inputs, source replacements, and required instruction extensions. Common algorithms, parameters, KATs, and adapters reuse reference implementations in `../ngcc/<candidate ID>/`. See [optimization integration](../../docs/en/optimization.md) for build methods and platform constraints.

AArch64 is the target execution architecture. Each implementation declares its AdvSIMD, AES, SHA, and other extension requirements. SVE/SVE2 implementations must also specify vector-length requirements.

See [AArch64 optimization performance](../../benchmarks/ngcc-opt-aarch64/README-en.md) and the corresponding algorithm evidence for measured environments, complete results, and validation scope.
