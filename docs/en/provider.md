# OpenSSL Provider

[中文](../zh/provider.md) · [Documentation](../README.md)

[`integrations/openssl/provider.c`](../../integrations/openssl/provider.c) exposes OpenSSL 3 KEYMGMT/KEM through `OSSL_provider_init()`. The algorithm list follows selected native KEM adapters and currently covers Scloud+ and MAMBA-Frost. The Provider reuses `libpqforge`, registers each complete algorithm identity once, and selects backends through parameters.

## Build and load

`PQFORGE_PROVIDER` is enabled by default. Build modules reside in `<build>/ossl-modules`; installed modules reside in `<prefix>/lib/ossl-modules`. The extension is `.dylib` on macOS and `.so` on Linux. See [Build](build.md) for installation.

```sh
openssl list -provider-path /tmp/pqforge-install/lib/ossl-modules \
  -provider default -provider pqforge -kem-algorithms
/tmp/pqforge-install/bin/pqforge test --api evp \
  --provider-path /tmp/pqforge-install/lib/ossl-modules
```

`OPENSSL_MODULES` can also specify the module directory. Applications explicitly load pqforge and a Provider supplying randomness, using a separate `OSSL_LIB_CTX` and the property `provider=pqforge`. The Provider child context uses host `RAND_bytes_ex()` services; generation or encapsulation fails when randomness is unavailable.

## Keys and KEM operations

KEYMGMT supports generation, raw import/export, size and identity queries, presence checks, matching and duplication. Public `pub` and private `priv` parameters are octet strings. Importing both checks consistency; public selections export only the public key.

Private-key duplication retains an immutable core object; public-only duplication creates an object containing public material only. Native raw keys can be imported through `EVP_PKEY_fromdata()`, and EVP raw keys can be used through the core API.

Private import checks format, coefficients and the embedded public-key hash. Full algebraic validation through `EVP_PKEY_private_check()` is not implemented and returns failure. `bits` and `security-bits` are target labels; `max-size` is ciphertext length.

| Parameter | Type | Purpose |
|---|---|---|
| `pqforge-backend` | UTF-8 | Select a backend during generation, initialization or operation setup |
| `pqforge-actual-backend` | UTF-8 | Query the actual backend |
| `pqforge-algorithm` | UTF-8 | Query the complete algorithm identity |
| `pqforge-source-commit` | UTF-8 | Query upstream source revision |
| `pqforge-ciphertext-bytes` | size_t | Query ciphertext length |
| `pqforge-shared-secret-bytes` | size_t | Query shared-secret length |

Backend names include `auto`, `scalar`, `neon`, `avx2` and `rvv`; availability depends on the build and runtime capabilities. Unsupported backends, unknown values and wrong parameter types fail. A new backend replaces the old operation only after successful setup; failures preserve the old operation. Before binding a key, the actual backend is `unresolved`.

`EVP_PKEY_encapsulate()` and `EVP_PKEY_decapsulate()` support length queries with null outputs. Calls with outputs check capacity and ciphertext size. Correctly sized invalid ciphertexts return success with a replacement secret. Capacity failures preserve outputs; internal failures clear them according to the core contract. Errors use the OpenSSL error queue; see [API](api.md).

## Concurrency, lifetime and installed applications

Each thread uses a separate `EVP_PKEY_CTX` and may share an immutable `EVP_PKEY`. Operations and duplicated contexts retain key and Provider references, so existing operations remain valid after releasing parent handles. Later algorithm lookup and thread random services require the relevant Provider to remain available. Frost's native reference AES path remains serialized per parameter instance.

[`examples/evp.c`](../../examples/evp.c) links only OpenSSL; the Provider loads the core at runtime. Installed modules locate the core in the same package through a relative RPATH.

```sh
/tmp/pqforge-consumer/evp_example /tmp/pqforge-install/lib/ossl-modules \
  scloudplus-ngcc2026-128-aes auto
python3 tools/benchmark.py --binary /tmp/pqforge-build/pqforge \
  --api evp --provider-path /tmp/pqforge-build/ossl-modules \
  --environment native --samples 30 --output /tmp/pqforge-evp.json
```

Native and EVP results use `native-api` and `evp-api`, respectively. Key-generation timing includes allocation and randomness; encapsulation and decapsulation use pre-created operations. Checks and cleanup are outside timing. See [performance collection](performance-collection.md) for the full policy.

## Validation scope and current limits

Existing checks cover native/EVP key import and encapsulation/decapsulation in both directions, raw sizes and bytes, public export scope, length queries, short buffers, replacement secrets for invalid ciphertexts, backend errors, duplication and release order, shared keys across four threads, and failures when host randomness is unavailable.

Build checks include Release, ASan/UBSan for selected parameters, configurations without SIMD or Frost, and installed external EVP applications, CLI and pkg-config. Historical execution records are in [source layout validation](../../tests/results/source-layout-validation.json). CTest generates tests for the current build. Run them after changes and record the build objects and results.

Full private-key algebraic checks, comprehensive allocation-failure injection, PEM/DER, PKCS#8, self-describing key containers, a signature Provider and TLS group negotiation are not provided.
