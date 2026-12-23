# PQForge

[中文](README.md)

[Chinese / English documentation](docs/README.md)

A post-quantum cryptography library providing algorithm sources, a unified C API, functional validation, timing and memory measurement, size data, and an OpenSSL 3 Provider.

## Paper

This repository is the public artifact for the paper

> Ningyue Zhang, Chenghao Chen, Yubo Zhao, Zhiliang An, Dawu Gu, Chi Zhang, and Pei Cao.
> **PQForge: Unified Implementation, Benchmarking, and Optimization of NGCC Post-Quantum Candidates on ARM and RISC-V.**
> Cryptology ePrint Archive, Paper 2026/3496, 2026.
> <https://eprint.iacr.org/2026/3496> · short link <https://ia.cr/2026/3496>

Every published table in the paper is generated from the CSVs in this repository by
committed scripts, and Appendix A of the paper lists all 576 published parameter sets
with before/after times and speedups on both targets.

```bibtex
@misc{cryptoeprint:2026/3496,
  author       = {Ningyue Zhang and Chenghao Chen and Yubo Zhao and Zhiliang An and Dawu Gu and Chi Zhang and Pei Cao},
  title        = {{PQForge}: Unified Implementation, Benchmarking, and Optimization of {NGCC} Post-Quantum Candidates on {ARM} and {RISC}-V},
  howpublished = {Cryptology {ePrint} Archive, Paper 2026/3496},
  year         = {2026},
  url          = {https://eprint.iacr.org/2026/3496}
}
```

<!-- memory-data:start -->
<!-- memory-data:aarch64:start -->
## Memory and size data (AArch64)

The repository provides measured AArch64 memory and sizes for reference and optimized implementations (macOS ARM64 with the Apple zone allocator).
The **[combined table](benchmarks/ngcc-opt-aarch64/memory/comparison.csv)** covers 589 reference configurations,
with both sides' workspace heap, live heap, stack watermark, RSS, differences, cases, statuses,
declared sizes and observed length ranges in each row.
Current coverage: 1158/1173 complete implementation configurations, 578 complete pairs, 0 timeouts.
Each configuration uses three cases and at most four test child processes; see the [memory collection guide](docs/en/memory-collection.md).

[Reference memory](benchmarks/ngcc/memory/aarch64/README-en.md) · [Optimized memory and comparisons](benchmarks/ngcc-opt-aarch64/memory/README-en.md)
<!-- memory-data:aarch64:end -->

<!-- memory-data:rva23:start -->
## Memory and size data (RVA23)

The repository provides measured RVA23 memory and sizes for reference and optimized implementations (Linux riscv64 with the glibc allocator).
The **[combined table](benchmarks/ngcc-opt-rva23/memory/comparison.csv)** covers 589 reference configurations,
with both sides' workspace heap, live heap, stack watermark, RSS, differences, cases, statuses,
declared sizes and observed length ranges in each row.
Current coverage: 1083/1092 complete implementation configurations, 503 complete pairs, 0 timeouts.
Child processes are pinned one per core; each configuration uses three cases, except a few very slow reference-only configurations which record one; see the [memory collection guide](docs/en/memory-collection.md).
AArch64 and RVA23 figures come from different operating-system allocators; absolute byte counts are not comparable across targets.

[Reference memory](benchmarks/ngcc/memory/rva23/README-en.md) · [Optimized memory and comparisons](benchmarks/ngcc-opt-rva23/memory/README-en.md)
<!-- memory-data:rva23:end -->
<!-- memory-data:end -->

The repository contains reference implementations for 119 NGCC candidates across x86, ARM, and RISC-V. Optimization coverage on each platform is shown below.

Coverage is the number of candidates with integrated optimized sources divided by the total number in that category.

**x86 (x86_64)**

| Category | Total candidates | Optimized implementations | Coverage |
|---|---:|---:|---:|
| Hash | 35 | 0 | 0.00% |
| KEM | 41 | 1 | 2.44% |
| KEX | 9 | 0 | 0.00% |
| Sign | 34 | 0 | 0.00% |
| Total | 119 | 1 | 0.84% |

**ARM (AArch64)**

| Category | Total candidates | Optimized implementations | Coverage |
|---|---:|---:|---:|
| Hash | 35 | 35 | 100.00% |
| KEM | 41 | 41 | 100.00% |
| KEX | 9 | 9 | 100.00% |
| Sign | 34 | 33 | 97.06% |
| Total | 119 | 118 | 99.16% |

**RISC-V (RVA23)**

| Category | Total candidates | Optimized implementations | Coverage |
|---|---:|---:|---:|
| Hash | 35 | 30 | 85.71% |
| KEM | 41 | 39 | 95.12% |
| KEX | 9 | 8 | 88.89% |
| Sign | 34 | 27 | 79.41% |
| Total | 119 | 104 | 87.39% |

## Quick start

Install a compiler, Python 3.9+, CMake, OpenSSL 3, and GMP; macOS ARM64 also requires MPFR. See the [build guide](docs/en/build.md) for all dependencies.

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

Algorithm sources are bundled with the repository. Their manifests retain source commits, author notices, and input digests. Builds use these sources directly; see [vendor](vendor/README-en.md).

## Usage and validation

| Topic | Entry |
|---|---|
| Algorithm names and directory IDs | [All 119 candidates](vendor/CANDIDATES-en.md), sorted by name with links to source directories |
| Reference sources and parameters | `vendor/ngcc/`; candidate adapters are in each candidate's `pqforge/` directory |
| Sources optimized for each architecture | `vendor/ngcc-opt-x86_64/`, `vendor/ngcc-opt-aarch64/`, `vendor/ngcc-opt-rva23/` |
| Optimization methods and adoption evidence | [AArch64 algorithm notes](benchmarks/ngcc-opt-aarch64/evidence), organized by candidate ID |
| C API and failure semantics | [API contract](docs/en/api.md), [NGCC API](docs/en/ngcc.md) |
| Usage examples | [C example](examples/kem.c), [OpenSSL EVP example](examples/evp.c) |
| OpenSSL Provider | [Integration guide](docs/en/provider.md), currently covering Scloud+ and Frost |
| Functional validation and KATs | `tests/`, `tools/test_ngcc.py`, `tools/test_ngcc_kats.py`, [KAT policy](docs/en/ngcc.md#validation-and-kats) |
| Performance tests and data | **[Three-platform Overview](benchmarks/overview.csv)** ([field guide](benchmarks/overview-en.md)), [complete AArch64 optimized CSV](benchmarks/ngcc-opt-aarch64/comparison.csv), [reference CSV for all 119 candidates](benchmarks/ngcc/aarch64/comparison.csv), [performance index](benchmarks/README-en.md), [collection guide](docs/en/performance-collection.md) |
| Memory and sizes | **[Combined table](benchmarks/ngcc-opt-aarch64/memory/comparison.csv)** · [Reference data](benchmarks/ngcc/memory/aarch64/README-en.md) · [Optimized data and comparisons](benchmarks/ngcc-opt-aarch64/memory/README-en.md) · [Methods](docs/en/memory-collection.md) |
| Implementation and backend design | [Architecture guide](docs/en/architecture.md) |
| Selective builds | [Candidate, parameter, and backend selection](docs/en/build.md#select-candidates-parameters-and-backends) |
| Contributing code, optimizations and repository maintenance | [Repository update and contribution rules](docs/en/update-rule.md) |

A clean checkout passed compilation acceptance for 119 candidates and 589 modules, framework regressions 15/15, loading of all installed modules, six selected workflows, and an independent C consumer. See the [source delivery acceptance summary](tests/results/source-delivery.json).

The **[complete AArch64 optimized CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)** contains 118 candidates, 576 parameters, and 2262 measured operation rows. The [AArch64 reference CSV](benchmarks/ngcc/aarch64/comparison.csv) uses `Reference_Implementation / reference` and covers all 119 candidates and 589 reference parameter entries: 580 successful, 5 excluded, and 4 officially restricted, with 15,472 successful samples. Optimized results and reference data are stored separately.

The [three-platform Overview](benchmarks/overview.csv) aligns each platform's reference and adopted implementation means by candidate, parameter, and operation. Assess individual optimization gains using the paired runs in the algorithm notes; Overview's historical reference baseline and the paired measurements may have different sampling conditions.

After completing the quick-start build, collect new results with the commands below. The default is 30 measurements per parameter, producing raw JSON samples, CSV operation statistics, and a status table:

```sh
python3 tools/performance.py baseline --id kem-01
python3 tools/performance.py baseline --samples auto
```

Running `baseline` without `--id` measures all reference candidates. Output goes to the system temporary directory by default. See the [collection guide](docs/en/performance-collection.md) for all options and publication table generation.

## Repository contents

`docs/` stores Chinese and English documentation under `zh/` and `en/`. In other directories, the default Markdown file is Chinese and its sibling `*-en.md` is English; each version links to the other language.

The repository retains runnable sources, necessary build and test tools, usage documentation, current validation evidence, and published timing, memory, and size results. Investigation drafts, one-off repair experiments, full execution logs, local environment records, and invalid measurements stay in local caches outside the workspace. Algorithm provenance, frozen KATs, and inputs required to reproduce experiments remain with the sources.

`src/core/` handles common objects, dispatch, and interfaces. Optimization directories are subdivided by candidate ID and backend for x86_64, AArch64, and RVA23. See the [source directory guide](vendor/README-en.md) for the instruction extensions required by each backend.

## License

PQForge's own code uses the [Apache License 2.0](LICENSE). Bundled third-party sources retain their authors' notices. See the [source directory guide](vendor/README-en.md) and the provenance manifests and licensing notes in candidate directories for source and authorization status.
