# NGCC modules, validation and KATs

[中文](../zh/ngcc.md) · [Documentation](../README.md)

PQForge integrates reference sources for 119 candidates covering KEMs, signatures, key exchange and hashes. See the [candidate index](../../vendor/CANDIDATES-en.md), `metadata/ngcc/candidates.json` and `vendor/ngcc/upstream.json` for identities and provenance. Repaired sources, build rules and frozen KAT digests are shipped with the repository; modules are compiled on the host.

Native KEM adapters and generic NGCC modules use `crypto.h` and `ngcc.h`, respectively. The Provider registers Scloud+ and MAMBA-Frost through the native path; reference and asm modules use the generic NGCC interface.

## Build and call modules

Reference and asm modules are compiled in isolated workspaces. See [Build](build.md) for selection and installation, and [Optimization](optimization.md) for architecture overlays.

```sh
# Reference modules for all candidates
cmake -S . -B /tmp/pqforge-ngcc -DCMAKE_BUILD_TYPE=Release \
  -DPQFORGE_CANDIDATES=all \
  -DPQFORGE_KEM_20_BACKENDS=reference \
  -DPQFORGE_KEM_35_BACKENDS=reference \
  -DPQFORGE_PROVIDER=OFF
cmake --build /tmp/pqforge-ngcc --parallel 1

/tmp/pqforge-ngcc/pqforge ngcc list /tmp/pqforge-ngcc/modules
/tmp/pqforge-ngcc/pqforge ngcc info \
  /tmp/pqforge-ngcc/modules/kem-01/lib/libAigis-enc1.so
/tmp/pqforge-ngcc/pqforge ngcc test \
  /tmp/pqforge-ngcc/modules/kem-01/lib/libAigis-enc1.so
```

`pqforge-ngcc` exposes the same commands. The standalone builder `tools/build_ngcc.py` supports `--only`, JSON `--selection`, an isolated `--work-dir` and `--module-output`; selection details are in [Build](build.md). Rebuild after changing flags or compatibility headers to avoid reusing stale objects.

## Module interface and ownership

The public header is [`pqforge/ngcc.h`](../../include/pqforge/ngcc.h). `pqf_ngcc_open()` loads a trusted local module; `pqf_ngcc_info()` returns its candidate ID, parameter, type and buffer sizes.

| Type | Operations |
|---|---|
| KEM | keygen, encaps, decaps |
| Signature | keygen, sign, verify |
| Hash | hash with message length specified in bits |
| Key exchange | initialize both parties, exchange round messages, derive both shared secrets |

`PQF_BUFFER.capacity` is allocated capacity; `length` is the input or actual output length. KEX metadata gives maximum sizes for both parties. One party's keys or state may be shorter or empty, and calls must preserve their actual lengths. The caller owns messages and state. Hash buffers must contain at least the bit length rounded up to bytes.

Each handle has independent DRNG state, seeded by a callback or system randomness. `pqf_ngcc_seed()` supports deterministic testing. Reference calls restore and save handle state under a global lock to protect mutable upstream globals. Closing a handle clears its random state; the caller clears output secrets with `pqf_cleanse()`.

## Validation and KATs

Normal flows and KATs are executed and recorded separately. Flow checks compare KEM secrets, test signature round trips and rejection of modified messages, compare KEX results, and check hash consistency and changes after modifying input. KATs replay fixed inputs against frozen expected bytes or digests.

Keep published expectations when they are reproducible. Missing vectors, mixed parameters, implementation mismatches or repairs that change outputs may require local KATs. Preserve original files and digests, and record the generation rationale, fixed seed, message, parameters, fields, generator and record count.

Freeze expectations before replaying them through the tested module. Cross-check with an independent driver, primitive or computation path; document shared algorithm cores when applicable. A local KAT establishes reproducibility of the repaired implementation. Algorithm security and specification coverage are documented separately.

Complete repair acceptance covers normal flows, abnormal inputs and applicable KATs for every selected parameter. Receipts bind module, harness, expectation manifest and source digests.

```sh
python3 tools/test_ngcc.py --source vendor/ngcc \
  --build-report /path/to/build.json \
  --runner /path/to/pqforge-ngcc \
  --output /path/to/native-results --mode native
python3 tools/test_ngcc.py --source vendor/ngcc \
  --build-report /path/to/build.json \
  --runner /path/to/pqforge-ngcc \
  --output /path/to/kat-results --mode kat
```

Per-parameter execution status and scope are in [verification.json](../../tests/results/ngcc/verification.json) and [verification.tsv](../../tests/results/ngcc/verification.tsv). Source delivery and layout migration are recorded in the [delivery receipt](../../tests/results/source-delivery.json) and [layout validation](../../tests/results/source-layout-validation.json). Records bind the module and source fingerprints used during testing. Validate subsequent repairs through this workflow and create new receipts.

The four official wide-output Phoenix parameters retain explicit restricted behavior. Independent experimental instances use distinct names; see [Phoenix](../../vendor/ngcc/sign-19/README-en.md). See [Garnet](../../vendor/ngcc/hash-11/README-en.md) for repaired KAT coverage limits. Long-running UVW acceptance status remains in the per-parameter records.

## Module distribution

```sh
python3 tools/package_ngcc.py \
  --build-reports /path/to/build.json \
  --output /path/to/ngcc-modules
```

Packages preserve candidate directories and include `modules.json` with binary SHA-256 digests. Packages are architecture specific. When rebuilding a candidate, pass build reports from oldest to newest; the final report takes precedence. Modules retain their platform runtime and OpenSSL/GMP dependencies. See [vendor](../../vendor/README-en.md) for provenance and licenses, and [performance collection](performance-collection.md) for statistics.


## Module memory and observed output lengths

Module metadata provides declared capacities, and successful API calls return observed lengths.
The [combined memory and size table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) records applicable public key,
secret key, ciphertext, signature, shared secret and digest fields; KEX also retains both parties' keys and message lengths per round.
See [memory collection](memory-collection.md) for field definitions and three-case validation.
