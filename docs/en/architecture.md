# Current architecture

[中文](../zh/architecture.md) · [Documentation](../README.md)

PQForge consists of a core C library, an OpenSSL Provider, CLI tools, candidate modules, and validation, timing and memory measurement tools. `vendor/ngcc/` is the common candidate baseline; architecture directories hold independent overlays. Capabilities are determined by the current selection and public headers.

## Two calling paths

The native KEM path uses [`crypto.h`](../../include/pqforge/crypto.h) for contexts, algorithm selection, immutable keys and independent operation contexts. It currently integrates Scloud+ and MAMBA-Frost. The Provider and native CLI reuse this core; see [API](api.md) and [Provider](provider.md).

The generic module path uses [`ngcc.h`](../../include/pqforge/ngcc.h) to load candidate libraries and call KEM, signature, KEX and hash operations. Reference and asm modules share this interface; module metadata records the actual backend. See [NGCC](ngcc.md) for loading and invocation.

A complete algorithm identity includes revision, parameter and specification variant. A backend implements that same algorithm. Backend changes preserve prescribed outputs and random-stream semantics; changes to the algorithm, primitive instantiation or wire format use a distinct identity.

## Source and build organization

```text
include/pqforge/             Public C interfaces
src/core/                   Objects, registry, dispatch, memory and errors
vendor/ngcc/                Candidate baselines, parameters, KATs and adapters
vendor/ngcc-opt-aarch64/     AArch64 overlays
vendor/ngcc-opt-x86_64/      x86_64 implementations
vendor/ngcc-opt-rva23/       RVA23 overlays
integrations/openssl/       OpenSSL Provider
tools/                      CLI, build, validation and sampling
tests/results/              Functional and source-delivery records
benchmarks/                 Reference and optimized timing, memory, sizes and algorithm evidence
docs/zh/, docs/en/          Chinese and English documentation
```

CMake generates registries, Provider lists, tests and install manifests from selected candidates, parameters and backends. Native adapters isolate upstream symbols in private libraries. Generic reference/asm modules preserve candidate directories and are built and installed separately. Provenance, module digests and selections identify the actual implementation being called; see [Build](build.md).

AArch64 NEON/AES, x86_64 AVX2/AES-NI and RVA23 RVV/crypto implementations declare their capability requirements separately. RVA23 has implemented overlays; the measured K3 platform is a RVA23U64 subset. Verify the actual ISA string, extension versions and required instruction support when building and publishing.

## Validation and performance boundaries

Public interfaces define ownership, buffer capacities, implicit rejection, randomness and errors. Native objects are reference counted. Generic module handles isolate DRNG state and protect mutable upstream globals.

Functional records cover normal flows, abnormal inputs and applicable KATs. Performance records identify actual APIs, backends, input sizes, timers, samples and build artifacts. Component gains, complete-flow gains and cross-platform distributions are interpreted separately. Validation receipts bind the source and module fingerprints used during testing; see [NGCC](ngcc.md) and [performance collection](performance-collection.md).

Raw key formats are supported. Self-describing containers, PEM/DER/PKCS#8, language bindings, a signature Provider and TLS group negotiation are not provided. PQForge's own code uses Apache-2.0; upstream licenses remain as recorded in provenance manifests and candidate declarations.


## Timing, memory and size data

Timing datasets follow reference implementations and target architectures. Memory uses the same implementation hierarchy:
`benchmarks/ngcc/memory/<target>/` stores reference modules, operations, sizes and samples;
`benchmarks/ngcc-opt-<target>/memory/` stores optimized samples and combined comparisons.
The current AArch64 entry is the [combined table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv).
See [memory collection](memory-collection.md) for methods and reproducible data flow.
