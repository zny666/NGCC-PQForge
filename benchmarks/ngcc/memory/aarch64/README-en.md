# aarch64 reference memory benchmarks

[中文](README.md) · [Methods and reproduction](../../../../docs/en/memory-collection.md) · [Combined table](../../../ngcc-opt-aarch64/memory/comparison.csv)

This directory contains 589 reference modules; 580 completed every case and mode.
The combined table covers 589 reference configurations with both sides' memory, differences,
case counts, statuses, declared sizes and observed length ranges.
Current coverage: 1158/1173 complete implementation configurations, 578 complete pairs, 0 timeouts.
Collected on macOS ARM64 with the Apple zone allocator; allocators differ between targets, so absolute byte counts are not comparable across them.

| File | Contents |
|---|---|
| [modules.csv](modules.csv) | Module memory peaks, case counts and statuses for this side |
| [operations.csv](operations.csv) | API workspace heap, live heap and stack watermark for this side |
| [samples.json](samples.json) | Rebuildable modes, cases, operations and sizes for this side |
| [sizes.csv](sizes.csv) | Declared and observed sizes for this side |


[Optimized and comparison directory](../../../ngcc-opt-aarch64/memory/README-en.md) · [Reference timing](../../aarch64/README-en.md)

Byte fields use bytes; reduction percentages use the 0–100 scale. Blank means missing or not applicable; measured zero is 0.
Each configuration uses three cases measured separately in native, heap and stack modes. Differences and reductions use complete pairs.
