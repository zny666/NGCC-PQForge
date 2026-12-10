# Build, selection and installation

[中文](../zh/build.md) · [Documentation](../README.md) · [Contribution and maintenance](update-rule.md)

PQForge ships candidate sources in the repository. The default CMake build includes native adapters for Scloud+ and MAMBA-Frost. Other candidates and architecture overlays are selected by candidate, parameter and backend. See [NGCC](ngcc.md) for module usage and the [API contract](api.md) for native calls.

## Dependencies and quick start

Install a C/C++ compiler, Python ≥ 3.9, CMake ≥ 3.20, make, OpenSSL ≥ 3.0 and GMP. The CTL path also requires MPFR on macOS ARM64 and uses GCC's libquadmath on Linux.

On Ubuntu, install `build-essential cmake libssl-dev libgmp-dev libmpfr-dev python3`. On macOS, Homebrew provides `cmake openssl@3 gmp mpfr`.

```sh
git clone https://github.com/zny666/NGCC-PQForge.git PQForge
cd PQForge
cmake -S . -B /tmp/pqforge-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/pqforge-build --parallel 4
ctest --test-dir /tmp/pqforge-build --output-on-failure
/tmp/pqforge-build/pqforge list
```

On macOS, add `-DOPENSSL_ROOT_DIR=/opt/homebrew/opt/openssl@3` if needed. `PQFORGE_NGCC_SOURCE` selects a complete baseline snapshot; `PQFORGE_OPT_SOURCE` selects an optimization snapshot matching the target architecture. Builds verify source digests. AArch64, x86_64 and RVA23 implementations reside in their respective `vendor/ngcc-opt-*` directories; candidate manifests define available parameters.

## Select candidates, parameters and backends

Candidate IDs are listed in the [candidate index](../../vendor/CANDIDATES-en.md). Replace hyphens with underscores and uppercase the ID in variable names: `kem-01` becomes `PQFORGE_KEM_01_PARAMETERS`.

| Setting | Meaning |
|---|---|
| `PQFORGE_CANDIDATES` | Candidate IDs; `all` selects all candidates, an empty value selects the core only |
| `PQFORGE_<ID>_PARAMETERS` | Per-candidate parameters; `all` selects all parameters supported by the selected backends |
| `PQFORGE_<ID>_BACKENDS` | Backend list; omitted values use the default selection |
| `PQFORGE_SELECTION` | JSON selection file replacing candidate and per-candidate selection |
| `PQFORGE_LEVELS` | Default parameter levels for native adapters |
| `PQFORGE_SIMD` | Build the host SIMD adapter by default |
| `PQFORGE_NGCC` | Generic loader; required for reference or asm modules |
| `PQFORGE_PROVIDER` | Build the Provider when a selected native KEM has Provider integration |
| `BUILD_TESTING` | Generate test programs and CTest cases |

`scalar` selects integrated native KEMs; `avx2` selects the native x86_64 Scloud+ adapter; `reference` selects candidate reference modules. AArch64 and RVA23 optimizations use `asm` for parameters covered by their manifests; see [Optimization](optimization.md). Unsupported backends and unknown parameters are rejected. Native Scloud+ and Frost parameters accept shorthand such as `128`; other parameters use their full submitted names. Quote semicolon-separated lists in the shell.

```sh
# Select only Scloud+-128 AVX2 on an x86_64 host
cmake -S . -B /tmp/pqforge-avx2 \
  -DPQFORGE_CANDIDATES=kem-35 \
  -DPQFORGE_KEM_35_PARAMETERS=128 \
  -DPQFORGE_KEM_35_BACKENDS=avx2

# Explicit reference parameters
cmake -S . -B /tmp/pqforge-reference \
  '-DPQFORGE_CANDIDATES=kem-01;hash-11' \
  -DPQFORGE_KEM_01_PARAMETERS=Aigis-enc1 \
  -DPQFORGE_HASH_11_PARAMETERS=Garnet_768

# Query submitted parameter names
python3 tools/build_selection.py --source vendor/ngcc \
  --work /tmp/pqforge-parameter-list --list-candidate kem-01
```

JSON may select both reference and asm backends, provided every selected parameter is supported by each selected backend. See [build-selection.json](../../examples/build-selection.json).

```json
{
  "schema": 1,
  "candidates": [
    {"id": "kem-20", "parameters": ["192", "256"], "backends": ["scalar"]},
    {"id": "kem-01", "parameters": ["Aigis-enc1"], "backends": ["reference"]}
  ]
}
```

```sh
cmake -S . -B /tmp/pqforge-selected \
  -DPQFORGE_SELECTION="$PWD/examples/build-selection.json"
cmake --build /tmp/pqforge-selected --parallel 4
```

Without an explicit selection, the default native adapters are Scloud+ and Frost. `PQFORGE_SIMD=OFF` disables default SIMD; `PQFORGE_FROST=OFF` removes Frost from default candidates. Explicit selections take precedence. `candidates: []` or an empty `PQFORGE_CANDIDATES` builds the core only. Reference and asm use the generic module interface; EVP uses native KEMs integrated with the Provider.

## Build outputs and installation

The resolved selection is saved in `generated/selection.json` and installed as `share/pqforge/selection.json`. Reference modules reside in `modules/<id>/lib/`, and asm modules in `asm-modules/<id>/lib/`; installation preserves their separate module directories. Both are built natively in isolated workspaces; cross-architecture configurations are rejected.

```sh
cmake --install /tmp/pqforge-selected --prefix /tmp/pqforge-install
cmake -S examples -B /tmp/pqforge-consumer \
  -DCMAKE_PREFIX_PATH=/tmp/pqforge-install
cmake --build /tmp/pqforge-consumer
/tmp/pqforge-consumer/kem_example
/tmp/pqforge-consumer/evp_example /tmp/pqforge-install/lib/ossl-modules
```

C/C++ applications link through `find_package(PQForge CONFIG)` and `PQForge::Crypto`, or use `pkg-config pqforge`. Private algorithm libraries are installed with the package. The Provider resides in `lib/ossl-modules` and finds the core through a relative RPATH. The EVP example links only OpenSSL; see [Provider](provider.md).

Reconfiguration removes deselected modules from the build directory. Remove files from an existing installation using its previous install manifest, or use a new prefix. Source provenance and delivery records are documented in [vendor](../../vendor/README-en.md) and the [delivery receipt](../../tests/results/source-delivery.json).

## Validation and performance

```sh
cmake -S . -B /tmp/pqforge-asan -DCMAKE_BUILD_TYPE=Debug \
  -DPQFORGE_LEVELS=128 -DPQFORGE_SANITIZE=ON
cmake --build /tmp/pqforge-asan --parallel 4
ctest --test-dir /tmp/pqforge-asan --output-on-failure
python3 tools/performance.py selected \
  --build-dir /tmp/pqforge-selected --samples 30
```

CTest cases follow the actual build selection. See [NGCC](ngcc.md#validation-and-kats) for full-candidate flow and KAT validation, and [performance collection](performance-collection.md) for sampling and publication.


## Memory collection tools

Memory collection on macOS ARM64 reuses the official module builders and core library, with Apple Clang building heap and stack probes.
Run build, calibration, size extraction and collection in order; see [memory collection](memory-collection.md) for commands and dependencies.
