# Reference implementation benchmarks

[中文](README.md)

This directory corresponds to the reference sources in [vendor/ngcc](../../vendor/ngcc). CSVs are separated by measured target. Each complete CSV covers all 119 candidates and uses `Reference_Implementation / reference`.

| Measurement target | Measurement environment | Results |
|---|---|---|
| AArch64 | Apple M4 Pro / macOS, one thread, no fixed CPU affinity | [CSV](aarch64/comparison.csv) · [Notes](aarch64/README-en.md) |
| x86_64 | Awaiting measurements | Store under `x86_64/` after collection |
| RVA23 (measured on K3) | SpacemiT K3, RVA23U64 subset, VLEN=256, cpu2 @2.2 GHz | [CSV](rva23/comparison.csv) · [Notes](rva23/README-en.md) |

Reference results include successful, excluded, and restricted statuses for all parameters. See the [performance index](../README-en.md) for optimized implementations and scalar controls using the same API, and the [candidate index](../../vendor/CANDIDATES-en.md) for names and candidate IDs.


## Reference memory and sizes

The [AArch64 reference memory directory](memory/aarch64/README-en.md) stores module peaks, operations, sizes and rebuildable samples.
The [combined table](../ngcc-opt-aarch64/memory/comparison.csv) aligns both implementations;
the [measurement guide](../../docs/en/memory-collection.md) defines fields and collection commands.
