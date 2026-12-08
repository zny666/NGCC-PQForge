# Candidate configuration

[中文](README.md)

- [ngcc/candidates.json](ngcc/candidates.json): the unified list of 119 candidates, read by build, packaging, reporting, and performance table generators.
- [ngcc/performance-policy.json](ngcc/performance-policy.json): performance collection exceptions, read by `tools/benchmark_all.py` and `tools/performance.py`. Candidates are included by default; this file records exclusions for UVW and the two TRINE-512 modules.

Source provenance and authorization notes are in [vendor/](../vendor/README-en.md); per-file relocation records are in [vendor/source-layout.json](../vendor/source-layout.json). Functional validation and delivery evidence are in [tests/results/](../tests/results/README-en.md), and performance data are in [benchmarks/](../benchmarks/README-en.md).

This directory does not store stage snapshots, optimization queue state, or local execution logs.
