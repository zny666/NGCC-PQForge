# Reference implementation performance

[中文](README.md)

This directory corresponds to the reference sources in [vendor/ngcc](../../vendor/ngcc). Tables are separated by measured target. Each table covers all 119 candidates and uses `Reference_Implementation / reference`.

| Measurement target | Measurement environment | Results |
|---|---|---|
| AArch64 | Apple M4 Pro / macOS, one thread, no fixed CPU affinity | [Comparison table](aarch64/COMPARISON-en.md) · [CSV](aarch64/comparison.csv) |
| x86_64 | Awaiting measurements | Store under `x86_64/` after collection |
| RVA23 (measured on K3) | SpacemiT K3, RVA23U64 subset, VLEN=256, cpu2 @2.2 GHz | [Comparison table](rva23/COMPARISON-en.md) · [CSV](rva23/comparison.csv) |

Reference results include successful, excluded, and restricted statuses for all parameters. See the [performance index](../README-en.md) for optimized implementations and scalar controls using the same API, and the [candidate index](../../vendor/CANDIDATES-en.md) for names and candidate IDs.
