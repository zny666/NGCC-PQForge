# PQForge

[中文](README.md)

[Chinese / English documentation](docs/README.md)

Reference and optimized implementations of all 119 NGCC candidate algorithms, with a unified C API, known-answer validation, and measured timing, memory and size data across three architectures.

## Paper

This repository is the artifact for

> Ningyue Zhang, Chenghao Chen, Yubo Zhao, Zhiliang An, Dawu Gu, Chi Zhang, and Pei Cao.
> **PQForge: Unified Implementation, Benchmarking, and Optimization of NGCC Post-Quantum Candidates on ARM and RISC-V.**
> Cryptology ePrint Archive, Paper 2026/3496, 2026.
> <https://eprint.iacr.org/2026/3496>

```bibtex
@misc{cryptoeprint:2026/3496,
  author       = {Ningyue Zhang and Chenghao Chen and Yubo Zhao and Zhiliang An and Dawu Gu and Chi Zhang and Pei Cao},
  title        = {{PQForge}: Unified Implementation, Benchmarking, and Optimization of {NGCC} Post-Quantum Candidates on {ARM} and {RISC}-V},
  howpublished = {Cryptology {ePrint} Archive, Paper 2026/3496},
  year         = {2026},
  url          = {https://eprint.iacr.org/2026/3496}
}
```

Every table in the paper is generated from the CSVs in this repository by committed scripts. Appendix A of the paper lists all 576 published parameter sets with before/after times and speedups.

## Coverage

Optimization work targets AArch64 and RVA23. The x86-64 tree is wired and currently holds one optimized candidate.

| Platform | Hash | KEM | KEX | Signature | Total |
|---|---:|---:|---:|---:|---:|
| x86-64 | 0/35 | 1/41 | 0/9 | 0/34 | **1/119** |
| AArch64 | 35/35 | 41/41 | 9/9 | 33/34 | **118/119** |
| RVA23 | 30/35 | 39/41 | 8/9 | 27/34 | **104/119** |

Counts are candidates with integrated optimized sources over candidates in that category.

## Quick start

Install a compiler, Python 3.9+, CMake, OpenSSL 3 and GMP; macOS ARM64 also needs MPFR. See the [build guide](docs/en/build.md).

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

Sources are bundled. Their manifests keep source commits, author notices and input digests; see [vendor](vendor/README-en.md).

## Data and documentation

| Topic | Entry |
|---|---|
| Candidate names and directory IDs | [All 119 candidates](vendor/CANDIDATES-en.md) |
| Reference sources | `vendor/ngcc/`; adapters live in each candidate's `pqforge/` directory |
| Optimized sources | `vendor/ngcc-opt-x86_64/`, `vendor/ngcc-opt-aarch64/`, `vendor/ngcc-opt-rva23/` |
| Optimization notes and evidence | [AArch64 notes](benchmarks/ngcc-opt-aarch64/evidence), organized by candidate ID |
| C API and failure semantics | [API contract](docs/en/api.md), [NGCC API](docs/en/ngcc.md) |
| Examples | [C example](examples/kem.c), [OpenSSL EVP example](examples/evp.c) |
| OpenSSL Provider | [Integration guide](docs/en/provider.md), covering Scloud+ and Frost |
| KATs and functional tests | `tests/`, [KAT policy](docs/en/ngcc.md#validation-and-kats) |
| Performance (timing) | [Three-platform overview](benchmarks/overview.csv) ([field guide](benchmarks/overview-en.md)), [performance index](benchmarks/README-en.md), [collection guide](docs/en/performance-collection.md) |
| Memory and sizes | AArch64: [combined table](benchmarks/ngcc-opt-aarch64/memory/comparison.csv), [reference](benchmarks/ngcc/memory/aarch64/README-en.md), [optimized](benchmarks/ngcc-opt-aarch64/memory/README-en.md) · RVA23: [combined table](benchmarks/ngcc-opt-rva23/memory/comparison.csv), [reference](benchmarks/ngcc/memory/rva23/README-en.md), [optimized](benchmarks/ngcc-opt-rva23/memory/README-en.md) · [Method](docs/en/memory-collection.md) |
| Architecture and design | [Architecture guide](docs/en/architecture.md) |
| Selective builds | [Candidate, parameter and backend selection](docs/en/build.md#select-candidates-parameters-and-backends) |
| Contributing | [Update and contribution rules](docs/en/update-rule.md) |

A clean checkout builds 119 candidates and 589 modules, passes 15/15 framework regressions, loads all installed modules, and runs six selected workflows plus an independent C consumer. See the [acceptance summary](tests/results/source-delivery.json).

To collect new timing data:

```sh
python3 tools/performance.py baseline --id kem-01
python3 tools/performance.py baseline --samples auto
```

Output goes to the system temporary directory by default. The [collection guide](docs/en/performance-collection.md) covers all options and publication table generation.

<!-- memory-data:start -->
<!-- memory-data:aarch64:start -->
## Memory and size data (AArch64)

Heap workspace, live heap, stack watermark and resident set, measured for reference and optimized implementations (macOS ARM64 with the Apple zone allocator); 1158 of 1173 configurations complete, 578 paired.

[Combined table](benchmarks/ngcc-opt-aarch64/memory/comparison.csv) · [Reference data](benchmarks/ngcc/memory/aarch64/README-en.md) · [Optimized data and comparisons](benchmarks/ngcc-opt-aarch64/memory/README-en.md) · [Method](docs/en/memory-collection.md)
<!-- memory-data:aarch64:end -->

<!-- memory-data:rva23:start -->
## Memory and size data (RVA23)

Heap workspace, live heap, stack watermark and resident set, measured for reference and optimized implementations (Linux riscv64 with the glibc allocator); 1083 of 1092 configurations complete, 503 paired.

[Combined table](benchmarks/ngcc-opt-rva23/memory/comparison.csv) · [Reference data](benchmarks/ngcc/memory/rva23/README-en.md) · [Optimized data and comparisons](benchmarks/ngcc-opt-rva23/memory/README-en.md) · [Method](docs/en/memory-collection.md)
<!-- memory-data:rva23:end -->
<!-- memory-data:end -->

## Repository structure

`docs/` holds Chinese and English documentation under `zh/` and `en/`. Elsewhere the default Markdown file is Chinese and its sibling `*-en.md` is English.

The repository keeps runnable sources, build and test tools, usage documentation, current validation evidence, and published timing, memory and size results. Drafts, one-off experiments, full execution logs and invalid measurements stay in local caches outside the workspace. Algorithm provenance, frozen KATs and reproduction inputs stay with the sources.

`src/core/` holds common objects, dispatch and interfaces. Optimization directories are subdivided by candidate ID and backend. See the [source directory guide](vendor/README-en.md) for the instruction extensions each backend requires.

## License

PQForge's own code uses the [Apache License 2.0](LICENSE). Bundled third-party sources keep their authors' notices. See the [source directory guide](vendor/README-en.md) and the provenance manifests in candidate directories.
