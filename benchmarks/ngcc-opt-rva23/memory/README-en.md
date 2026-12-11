# rva23 reference and optimized memory benchmarks

[中文](README.md) · [Methods and reproduction](../../../docs/en/memory-collection.md) · [Combined table](comparison.csv)

This directory contains 503 optimized modules; 503 completed every case and mode.
The combined table covers 589 reference configurations with both sides' memory, differences,
case counts, statuses, declared sizes and observed length ranges.
Current coverage: 1083/1092 complete implementation configurations, 503 complete pairs, 0 timeouts.
Collected on Linux riscv64 with the glibc allocator; allocators differ between targets, so absolute byte counts are not comparable across them.

| File | Contents |
|---|---|
| [modules.csv](modules.csv) | Module memory peaks, case counts and statuses for this side |
| [operations.csv](operations.csv) | API workspace heap, live heap and stack watermark for this side |
| [samples.json](samples.json) | Rebuildable modes, cases, operations and sizes for this side |
| [sizes.csv](sizes.csv) | Declared and observed sizes for all built modules |
| [comparison.csv](comparison.csv) | Combined memory and sizes, with complete-pair differences |
| [statuses.csv](statuses.csv) | Both sides' statuses and failure details |
| [summary.csv](summary.csv) | Coverage and memory changes by algorithm type |
| [candidates.csv](candidates.csv) | Module and complete-pair counts by candidate |
| [fields.csv](fields.csv) | Units, definitions and blank semantics |
| [environment.json](environment.json) | Commit, methods, input hashes and budgets |


[Reference directory](../../ngcc/memory/rva23/README-en.md) · [Optimized timing](../README-en.md)

Byte fields use bytes; reduction percentages use the 0–100 scale. Blank means missing or not applicable; measured zero is 0.
Each configuration uses three cases by default; a few very slow reference-only configurations record one (see environment.json). Modes are measured separately. Differences and reductions use complete pairs.
