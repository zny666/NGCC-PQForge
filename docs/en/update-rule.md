# Repository update and contribution rules

[中文](../zh/update-rule.md) · [Documentation](../README.md)

This guide is for contributors submitting code, algorithm optimizations and documentation, and for maintainers reviewing changes. Identify whether a change affects the core API, a reference candidate, an architecture implementation or published results, then submit its sources, validation and documentation together. Commands run from the repository root; examples put builds, logs and temporary files under `/tmp/`.

## 1. Where to start

| Topic | Authoritative entry |
|---|---|
| Current directories, call paths and capabilities | [Architecture](architecture.md), [root README](../../README-en.md) |
| Candidate IDs, algorithm names and source locations | [Candidate index](../../vendor/CANDIDATES-en.md) |
| Dependencies, candidate/parameter/backend selection and installation | [Build](build.md), [selection example](../../examples/build-selection.json) |
| Public interfaces and ownership | [Native API](api.md), [module interface](ngcc.md), [public headers](../../include/pqforge/) |
| Architecture coverage and hardware requirements | [Optimization](optimization.md), [AArch64 sources](../../vendor/ngcc-opt-aarch64/), [RVA23 sources](../../vendor/ngcc-opt-rva23/), [x86_64 sources](../../vendor/ngcc-opt-x86_64/) |
| Published performance and fields | [Performance index](../../benchmarks/README-en.md), [collection and publication](performance-collection.md), [Overview guide](../../benchmarks/overview-en.md) |
| Memory, sizes and resource comparisons | [Combined table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv), [memory collection](memory-collection.md) |
| Provenance, licenses and file fingerprints | [Source guide](../../vendor/README-en.md), [relocation manifest](../../vendor/source-layout.json) |

Distinguish the author's historical layout from the current PQForge layout when reading retained upstream documentation. `vendor/ngcc/UPSTREAM-README.md` and historical candidate reports provide provenance. Current build instructions live in this repository's `docs/`; current performance entries live in `benchmarks/README.md`.

## 2. Architecture and directory responsibilities

```mermaid
flowchart LR
  Selection["CMake and build selection"] --> Native["Native KEM adapters"]
  Selection --> Modules["reference / asm dynamic modules"]
  Native --> Core["src/core and crypto.h"]
  Core --> Provider["OpenSSL Provider / native CLI"]
  Modules --> Loader["ngcc.h and module CLI"]
  Baseline["vendor/ngcc common baseline"] --> Native
  Baseline --> Modules
  Overlays["vendor/ngcc-opt-* overlays"] --> Modules
  Overlays --> Native
  Modules --> Evidence["Validation / sampling / benchmarks"]
```

The native path currently integrates Scloud+ and MAMBA-Frost through `include/pqforge/crypto.h` and serves the Provider. The generic path loads KEM, signature, KEX and hash candidates through `include/pqforge/ngcc.h`. When adding an EVP algorithm, submit its native adapter, Provider registration and EVP tests together.

| Directory | Contributions |
|---|---|
| `include/pqforge/` | Public C APIs, types and contracts; update callers, tests and API documentation together |
| `src/core/` | Object lifecycle, dispatch, platform capabilities, module loading, memory and errors |
| `integrations/openssl/` | Provider operations and parameters; update EVP tests and Provider documentation |
| `vendor/ngcc/<id>/` | Candidate reference sources, parameters, Makefile, adapters, frozen KATs and algorithm notes |
| `vendor/ngcc-opt-<target>/<id>/` | Currently adopted architecture implementations and integration manifests |
| `metadata/ngcc/` | Candidate identity, inclusion and performance exclusion/restriction policies |
| `tools/`, `tests/` | Reusable build, validation and sampling tools, and regressions |
| `benchmarks/` | Current reference results, adopted optimized results, environments and validation scope |
| `tests/results/` | Concise receipts for executed validation, preserving tested objects and coverage |
| `docs/zh/`, `docs/en/` | Chinese and English usage and maintenance documentation |

Candidate adapters live beside their algorithm sources under the candidate's `pqforge/` directory. `src/algorithms/` is the former location. Build into isolated directories and keep complete execution materials in caches outside the repository.

## 3. What a contribution contains

Inspect `git status --short` and the actual diff before selecting files for submission. Organize each PR around one independently verifiable objective. Use a descriptive title; explain the trigger, final behavior, affected candidates/parameters/architectures and executed validation in its body.

Include at least:

1. Change identity: candidate ID, full parameter name, architecture, API and backend; for core changes, list affected interfaces.
2. Implementation: changed call paths, algorithms or data layouts, and required instruction extensions.
3. Correctness: commands, environment, tested object fingerprints, pass/fail status and uncovered cases.
4. Performance where applicable: reference and adopted objects, sample counts, timing method, individual operations and complete workflow changes.
5. Documentation and manifests: usage notes, provenance fingerprints, selection records and result entries updated.

Results must correspond to the final submitted code. Rebuild and revalidate affected objects after changing sources, compiler options or dependencies following a measurement. State incomplete, restricted or failed validation explicitly and preserve its actual cause.

## 4. Where to submit algorithm optimizations

### 4.1 Place sources by architecture

| Target | Source location | Current integration |
|---|---|---|
| AArch64 | `vendor/ngcc-opt-aarch64/<id>/` | `implementation.json`, `tools/arm_optimization.py`, generic `asm` backend |
| RVA23 / RISC-V | `vendor/ngcc-opt-rva23/<id>/` | `implementation.json`, `tools/rva23_optimization.py`, generic `asm` backend |
| x86_64 | `vendor/ngcc-opt-x86_64/<id>/` | Existing Scloud+ uses native `kem-35/avx2/`; other candidates also need build selection, invocation and validation integration |

Use the IDs in the [candidate index](../../vendor/CANDIDATES-en.md): Scloud+ is `kem-35`, MAMBA-Frost is `kem-20`. Reuse shared parameters and common algorithms from the reference directory. Keep assembly, glue, parameter specializations and private backend headers in the appropriate optimization directory.

Typical AArch64 and RVA23 layout:

```text
vendor/ngcc-opt-<target>/<id>/
  implementation.json
  asm/*.S
  *_asm.c / *_rvv.c
  README.md
  README-en.md
```

Optimization coverage counts parameters that are built and callable. `assembly` lists compiled `.S` files under `asm/`; C implementations and intrinsics use the corresponding build path. The two existing `asm` builders require real assembly inputs. When adding another integration route, submit build support, invocation paths and regression tests together.

### 4.2 Fill the overlay manifest correctly

See the [AArch64 Scloud+ manifest](../../vendor/ngcc-opt-aarch64/kem-35/implementation.json) and [RVA23 Aigis manifest](../../vendor/ngcc-opt-rva23/kem-01/implementation.json):

- `schema: 1`, `id`: manifest format and candidate identity.
- `parameters`: supported full names matching reference build parameters.
- `assembly`: compiled assembly inputs; `required_features`: actual hardware requirements.
- `default`: default overlay; `overrides`: overlays selected by full parameter name.
- `replace`: replacements identified by unique reference file suffix; `add`: extra glue or inputs.
- `include_dirs`, `defines`: include paths and macros; RVA23 can also declare `march`, `mtune`.

The builder selects one complete configuration per parameter: its `overrides` entry when present, otherwise `default`. Each configuration supplies all replacements, additional files and compiler settings needed for that parameter. Paths are relative to the manifest directory and checked by the builder. Maintain references when using `_shared/` components; declare RVA23 build fallbacks in `_shared/fallbacks.json`.

### 4.3 Preserve algorithm and interface semantics

Backend optimizations preserve algorithm identity, parameters, encodings, random streams, output lengths, error returns and implicit rejection. Cover valid inputs, invalid inputs, buffer boundaries, aliases and intermediate integer truncation. Review branches, memory addresses and cleanup when optimizing secret data paths.

Use a separate identity and document compatibility when changing primitive instantiation, wire formats or security parameters. Reference implementation corrections follow the repair flow and update the corresponding KATs and provenance.

### 4.4 Build, validate, measure and adopt

1. Build on the corresponding native architecture. Record actual compiler, ISA, options and input fingerprints. Detailed AArch64/RVA23 commands are in [optimization integration](optimization.md#overlay-manifests-and-builds).
2. Run differential tests, normal workflows, invalid-input tests and applicable KATs on final modules. Freeze reference expectations first; cross-check through an independent path and state any shared implementation.
3. Measure matched parameters, APIs, messages and deterministic inputs. Retain individual operations, complete workflows, sample counts, raw timings, normalization and module fingerprints.
4. Use batched timing for short operations and state actual sample counts for slow ones. Keep each algorithm operation single-threaded and record actual affinity, frequency and hardware conditions.
5. Submit adopted sources, final results and concise documentation together. Keep rejected attempts, earlier implementations and full archives outside the repository.

The 2.5× qualification and 3.5× target of `--qualify` belong to a specific mode of the existing paired tools. General optimization contributions are evaluated using actual correctness and gains; follow the extra requirements when using that mode. Report component, single-operation and complete-workflow gains separately.

## 5. Reference repairs and new candidates

Reference changes involve `vendor/ngcc/<id>/`, candidate Makefiles, applicable `pqforge/metadata.json`, provenance and validation receipts. Preserve author notices and licenses. For new third-party implementations, document upstream repository, source commit, licensing status, modifications and necessary generated inputs.

Snapshots with `upstream.json` are checked against SHA-256 before building. Reference repairs require rebuilding, validation and source promotion. Read [promote_ngcc_sources.py](../../tools/promote_ngcc_sources.py) `--help` and existing receipt structures; the tool requires matching composition and module packages. Generate a reviewable snapshot outside the repository first. Preserve original source identity and repair provenance while updating current file fingerprints, module fingerprints, KATs and affected relocation records. The documentation fingerprint tool handles Markdown only.

Adding an algorithm outside the current candidate set also affects `metadata/ngcc/candidates.json`, type/API adapters, build selection, CLI identification, installation/packaging, tests and the candidate index. Full-table generators currently enforce coverage constraints including 119 candidates. Adjust generators and tests together and regenerate complete tables from the new data.

Keep the provenance of original KAT expectations and local repaired expectations separately. When a repair changes outputs, document fixed seeds, input fields, record counts and generators, then replay final modules against frozen expectations. See [validation and KATs](ngcc.md#validation-and-kats).

## 6. Where to submit performance and validation evidence

| Content | Location |
|---|---|
| Platform reference samples and data quality | `benchmarks/data/<target>/` |
| Reference results and operation statistics | `benchmarks/ngcc/<target>/comparison.csv`, with compact `README.md` and `README-en.md` notes |
| Adopted optimization statistics | `benchmarks/ngcc-opt-<target>/comparison.csv` |
| Algorithm methods, adoption and validation scope | `benchmarks/ngcc-opt-<target>/evidence/<id>/README.md`, `README-en.md` |
| Platform notes and navigation | `benchmarks/ngcc-opt-<target>/README.md`, `README-en.md` |
| Cross-platform overview | `benchmarks/overview.csv`, with `overview.md` and `overview-en.md` field guides |
| Functional validation receipts | `tests/results/` |

All platforms use CSVs as their complete reference and optimization results. Directory notes provide navigation, measurement conditions, and validation scope. Generators output CSVs and compact notes without duplicating per-parameter Markdown tables. x86_64 currently records pending measurements; add target-specific publication and generation support when introducing measured data, and populate fields from actual results.

Keep project summaries, aggregate coverage, and navigation in the homepage and directory indexes. Put individual algorithms' parameter details, optimization progress, performance gains, and validation records in their evidence documents. Check aggregate statistics against integrated manifests and final CSVs, and keep shared integration guides focused on reusable methods and platform constraints.

Publish only the two README versions in each algorithm evidence directory. Its aggregate size, including all parameters and subdirectories, is capped at **100,000 bytes**. Explain the optimization target, method, adopted implementation, parameter coverage, validation, performance and limitations. Keep complete samples, build logs, snapshots, binaries and archives outside the repository and retain traceability.

CSV identity combines candidate, parameter, backend, API and operation. Keep one currently adopted result per identity. Confirmed reference data replace the corresponding entries directly. Use fixed filenames and show final results in performance entries; preserve timings, sample counts, experimental parameter labels and necessary environment information.

Generate mean, median, P95, standard deviation, minimum/maximum and N from actual samples. Retain missing, excluded, restricted and clock-resolution states. Label estimated cycles separately from hardware counter readings. Store reference and optimized data separately, aligning them using the [data and statistics policy](performance-collection.md#data-and-statistics).

Export and review results outside the repository before updating published inputs, then regenerate tables and the overview:

```sh
python3 tools/generate_performance_comparison.py
python3 tools/generate_optimized_comparison.py
python3 tools/check_evidence_size.py
```

The reference generator defaults to AArch64; other platforms use its `--data`, `--inventory` and `--output` arguments. Prepare and review the platform inputs before generation, then inspect CSV, bilingual documentation and overview diffs.

## 7. Documentation to update with code

| Change | Update together |
|---|---|
| Public API, errors, buffers or randomness | `docs/{zh,en}/api.md` or `ngcc.md`, header comments, examples and API tests |
| Build options, selection, dependencies or installation | `docs/{zh,en}/build.md`, `examples/`, selection/installation tests and CI |
| Provider algorithms, properties or backend behavior | `docs/{zh,en}/provider.md`, EVP examples and Provider tests |
| Core call paths or directory responsibilities | `docs/{zh,en}/architecture.md`, root README and source guide |
| Algorithm or architecture optimization | Source README, `implementation.json`, algorithm evidence and platform README; update root coverage and candidate index when coverage changes |
| Performance, sampling or statistical fields | Published inputs and generators, collection/data-quality notes, reference/optimized tables, overview and root summaries |
| Added, removed or moved documents/files | Both languages, incoming links, indexes such as `docs/README.md`, and applicable source/relocation fingerprints |
| Contribution workflow | Both versions of this guide and corresponding tools/CI |

### Language, path and historical-link rules

- `docs/` uses `docs/zh/<name>.md` and `docs/en/<name>.md`, listed together in `docs/README.md`.
- Elsewhere, `<name>.md` defaults to Chinese and its English sibling is `<name>-en.md`; both provide language links.
- Ordinary documentation links select the current language. Language switches and bilingual indexes explicitly link both. CSV, source and JSON files are shared.
- Use relative repository links. Wrap paths containing spaces or parentheses in `<...>`, or URL-encode them.
- Update incoming links and `#heading-anchors` when moving files or headings. Link source directories as directories; prefer the corresponding README for documentation entries.
- For historical materials absent from the repository, retain a source URL or literal original path and identify provenance. The offline checker verifies repository targets; maintainers check external site availability separately.
- Examples distinguish source paths, build directories and generated files; use actual tool output locations.

### Documentation fingerprints

After editing Markdown covered by manifests, review both languages, links and content, then run:

```sh
python3 tools/update_documentation_hashes.py --write
python3 tools/update_documentation_hashes.py
python3 -m unittest discover -s tests -p 'test_source_*.py'
```

The tool refreshes current hashes only for existing Markdown entries in `upstream.json` and documentation rows in `source-layout.json`. It preserves `source_commit`, `original_sha256` and upstream original-document hashes. It validates all non-Markdown inputs first and stops on source changes. New sources, provenance changes and algorithm repairs follow section 5.

## 8. Checks before submission

Start every contribution with documentation and provenance checks:

```sh
python3 tools/check_documentation.py
python3 tools/update_documentation_hashes.py
python3 tools/check_evidence_size.py
python3 -m unittest discover -s tests -p 'test_source_*.py'
git diff --check
```

For code contributions, also run builds, CTest, invalid-input tests and applicable KATs according to scope. Build/selection changes use `test_build_selection.py`; architecture changes use `test_arm_optimization.py` or `test_rva23_optimization.py`; statistics/publication changes use relevant tests including `test_performance_comparison.py` and `test_benchmark_publication.py`. Checker changes use `test_documentation.py`.

Basic core-library or Provider verification:

```sh
cmake -S . -B /tmp/pqforge-contribution -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/pqforge-contribution --parallel 2
ctest --test-dir /tmp/pqforge-contribution --output-on-failure
cmake --install /tmp/pqforge-contribution --prefix /tmp/pqforge-contribution-install
cmake -S examples -B /tmp/pqforge-consumer \
  -DCMAKE_PREFIX_PATH=/tmp/pqforge-contribution-install
cmake --build /tmp/pqforge-consumer
```

Use a debug build with `-DPQFORGE_SANITIZE=ON` for memory, length and ownership changes. Current CI covers Linux x86_64/AArch64 builds and sanitizers; see the [workflow](../../.github/workflows/build.yml). Validate platform optimizations on actual target hardware and include test records for RVA23 or the instruction extensions used in the PR.

## 9. Maintainer merge checklist

- [ ] Final sources, parameters, architecture and backend identities agree and are selected by the actual build.
- [ ] Licensing and author notices are intact; provenance, current fingerprints and tested objects are traceable.
- [ ] Applicable normal workflows, invalid inputs, differential tests and KATs have run; coverage and limitations are stated.
- [ ] Optimization reports include complete-workflow changes and published results match adopted sources.
- [ ] Both languages, root entries, candidate index, platform notes and generated tables are synchronized.
- [ ] Links, documentation hashes, evidence sizes, relevant regressions and `git diff --check` pass.
- [ ] Build directories, full logs, binaries, personal environment details and rejected attempts remain outside the repository.

Maintainers review and merge according to the PR's actual scope. Publication summaries describe completed results with corresponding records.


## Publishing memory and sizes

Store reference data in `benchmarks/ngcc/memory/<target>/` and optimized data with combined tables in `benchmarks/ngcc-opt-<target>/memory/`.
Publish both sides' `samples.json`, the optimized side's `environment.json` and generated CSVs. Keep full logs and build products outside the repository.
Rebuild the same combined table when confirmed configurations change, then synchronize the homepage, memory directory pages and documentation navigation:

```sh
python3 tools/generate_memory_comparison.py --source-root . --output-root .
python3 tools/check_documentation.py --source-root .
```

The generator synchronizes homepage memory coverage and both directory pages. See [memory collection](memory-collection.md) for collection, pairing and units.

Markdown retains methods, explanations, compact summaries and navigation; per-parameter results use CSV.
`check_documentation.py` verifies local links, heading anchors, language pairs and table sizes.
Run the corresponding regression tests after changing the checker or reference table generator:

```sh
python3 -m unittest discover -s tests -p test_documentation.py
python3 -m unittest discover -s tests -p test_performance_comparison.py
```
