# rva23 reference memory benchmarks

[中文](README.md) · [Methods and reproduction](../../../../docs/en/memory-collection.md) · [Combined table](../../../ngcc-opt-rva23/memory/comparison.csv)

This directory contains 589 reference modules; 580 completed every case and mode.
The combined table covers 589 reference configurations with both sides' memory, differences,
case counts, statuses, declared sizes and observed length ranges.
Current coverage: 1070/1079 complete implementation configurations, 490 complete pairs, 0 timeouts.
Collected on Linux riscv64 with the glibc allocator; allocators differ between targets, so absolute byte counts are not comparable across them.

| File | Contents |
|---|---|
| [modules.csv](modules.csv) | Module memory peaks, case counts and statuses for this side |
| [operations.csv](operations.csv) | API workspace heap, live heap and stack watermark for this side |
| [samples.json](samples.json) | Rebuildable modes, cases, operations and sizes for this side |
| [sizes.csv](sizes.csv) | Declared and observed sizes for this side |


[Optimized and comparison directory](../../../ngcc-opt-rva23/memory/README-en.md) · [Reference timing](../../rva23/README-en.md)

Byte fields use bytes; reduction percentages use the 0–100 scale. Blank means missing or not applicable; measured zero is 0.
Each configuration uses three cases by default; a few very slow reference-only configurations record one (see environment.json). Modes are measured separately. Differences and reductions use complete pairs.
