# Bundled algorithm source

算法名称与编号的完整对照见 [全部 119 个候选索引](CANDIDATES.md)，包含名称、编号、基线源码和已接入的架构优化源码链接。`kem`、`sign`、`kex`、`hash` 分别表示密钥封装、数字签名、密钥交换和哈希。数字部分沿用 NGCC harness 的候选标识。

常用对应为 **Scloud+ = `kem-35`**、**MAMBA-Frost = `kem-20`**。同一候选在基线与优化目录中使用同一编号，例如 `ngcc/kem-35/` 与 `ngcc-opt-aarch64/kem-35/neon/` 都对应 Scloud+。

`ngcc/` contains the actual reference source, PQForge repairs, parameter tables,
compatibility code and per-candidate Makefiles for all 119 retained candidates.
It also contains the four separately named Phoenix Wide v1 experimental
instances. The top-level directories are:

```text
vendor/
  ngcc/                 candidate baselines, parameters and regression inputs
    kem-20/pqforge/      MAMBA-Frost adapter
    kem-35/pqforge/      Scloud+ adapter
  ngcc-opt-x86_64/       candidate-specific x86_64 kernels (Scloud+ AVX2)
  ngcc-opt-aarch64/      candidate-specific AArch64 kernels (Scloud+ NEON)
  ngcc-opt-rva23/        selected RVA23 target; implementation pending
```

Optimizations are organized by candidate ID and backend inside each target
directory. Shared scalar code and parameters are reused from `ngcc/`.
Instruction requirements are documented in each optimization directory.
`src/core/` contains the generic framework; candidate adapters live next to
their candidate sources.

Clone PQForge, install the system dependencies listed in `docs/build.md`, and
build directly. No second algorithm repository or manual repair step is needed:

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

Each implemented snapshot's `upstream.json` records the original repository, pinned commit and SHA-256
of every distributed input. The build checks those hashes. Author notices and
required precomputed source tables are retained. Generated objects, libraries,
local source symlinks and build logs are not versioned.

`vendor/source-layout.json` records byte-identical deduplication, moved
inputs and original snapshot identities. Scloud+ KAT text inputs are now at
`ngcc/kem-35/Implementations and Test_Vectors/Test_Vectors/`.
Unique ancillary upstream build files and author notes are retained in
`kem-35/pqforge/upstream-notes/` for provenance; PQForge builds through
the root CMake and per-candidate NGCC Makefiles.

The NGCC baseline snapshot follows the exact origins of the current 589-module
integration package. Its provenance is in `pqforge-source-promotion.json` and
`validated-modules.json`; those module hashes describe the previously measured
package, not a promise that local rebuilds have identical binary bytes.
`pending-source-revisions.json` records the additional corrected UVW source.
UVW's complete validation remains pending; the four original Phoenix-SM3 wide
profiles remain guarded. The four experimental profiles carry no assessed
security-level claim.

Frozen KAT digest manifests are distributed. The harness regenerates vectors
from source and compares those digests, so the large original text files are
not required for ordinary replay of NGCC modules. Scloud+ native API tests use
the retained text inputs. Local repaired KAT provenance is retained in
`tests/results/ngcc/` and the generation tools. The experimental profiles use their
separate local KAT workflow rather than claiming compatibility with the
original guarded profiles.

Candidate integration metadata lives with its source under
`<candidate>/pqforge/metadata.json` where available. These descriptors retain
source pins, author/license status and implementation limitations; the shared
candidate inventory remains in `metadata/ngcc/candidates.json`.
