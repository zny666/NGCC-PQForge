# Bundled algorithm sources

[中文](README.md)

See the [contribution and maintenance rules](../docs/en/update-rule.md) for updates to code, optimized implementations and provenance manifests.

See the [index of all 119 candidates](CANDIDATES-en.md) for the complete mapping of algorithm names to IDs, with links to baseline sources and integrated architecture optimization sources. `kem`, `sign`, `kex`, and `hash` denote key encapsulation, digital signatures, key exchange, and hashing. The numeric portion retains the NGCC harness candidate ID.

Common mappings are **Scloud+ = `kem-35`** and **MAMBA-Frost = `kem-20`**. Baseline and optimization directories use the same ID for a candidate: for example, `ngcc/kem-35/` and `ngcc-opt-aarch64/kem-35/neon/` both correspond to Scloud+.

`ngcc/` contains reference sources for all 119 candidates, PQForge fixes, parameter tables, compatibility code, each candidate's Makefile, and four independently named experimental Phoenix Wide v1 instances. The directory layout is:

```text
vendor/
  ngcc/                 Candidate baseline sources, parameters, and regression test inputs
    kem-20/pqforge/      MAMBA-Frost adapters
    kem-35/pqforge/      Scloud+ adapters
  ngcc-opt-x86_64/       x86_64 optimized kernels, including Scloud+ AVX2
  ngcc-opt-aarch64/      AArch64 candidate optimized kernels
  ngcc-opt-rva23/        RVA23 candidate optimized kernels
```

Optimization directories are organized by candidate ID and backend for each target architecture. Shared scalar code and parameters reuse implementations in `ngcc/`. See each optimization directory's notes and configuration for required instruction extensions. `src/core/` contains the common framework; candidate adapters reside with their algorithm sources.

Clone PQForge and install the system dependencies from the [build guide](../docs/en/build.md), then build directly:

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

Each source snapshot's `upstream.json` records its original repository, pinned commit, and SHA-256 digests of bundled inputs; builds verify those digests. Author notices and required precomputed source tables remain with the sources. Generated object files, libraries, local source symlinks, and build logs are excluded from version control.

Markdown documents use a default Chinese version and an English `*-en.md` sibling. Manifests record both current digests and retain upstream original document digests under `documentation_localization.original_documents`. Algorithm sources and original commit identities remain unchanged.

`vendor/source-layout.json` records byte-identical file deduplication, input relocations, and original snapshot identities. Scloud+ KAT text inputs reside in `ngcc/kem-35/Implementations and Test_Vectors/Test_Vectors/`. Upstream-specific auxiliary build files and author notes remain in `ngcc/kem-35/pqforge/upstream-notes/` for provenance. PQForge builds through the root CMake configuration and each candidate's NGCC Makefile.

The NGCC baseline snapshot is the source origin for the current integration package of 589 modules; see `pqforge-source-promotion.json` and `validated-modules.json` for provenance. Their module digests identify measured binary packages; locally rebuilt binaries may have different digests. `pending-source-revisions.json` records supplementary UVW source corrections. Full UVW validation has pending items, four original wide-output Phoenix-SM3 parameters remain restricted, and security levels for the four experimental parameters remain unevaluated.

The repository provides frozen KAT digest manifests. The harness regenerates vectors from sources and compares digests, so routine NGCC module validation can use these manifests directly. Scloud+ native API tests use retained text inputs. See `tests/results/ngcc/` and vector generation tools for provenance of locally repaired KATs. Experimental parameters use independent local KAT workflows, with compatibility scope defined by their respective records.

Candidate integration metadata is bundled under `<candidate ID>/pqforge/metadata.json` where provided, recording the pinned source version, authors, authorization status, and implementation limitations. The shared candidate manifest resides in `metadata/ngcc/candidates.json`.
