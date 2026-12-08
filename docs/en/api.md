# Native C API contract

[中文](../zh/api.md) · [Documentation](../README.md)

The public header is [`pqforge/crypto.h`](../../include/pqforge/crypto.h); functions are provided by `libpqforge`. This interface covers integrated native KEMs. The four operation families for generic candidate modules are documented in [NGCC](ngcc.md). Success returns `PQF_OK`; errors are negative and can be described with `pqf_error_string()`.

## Objects and backends

Create a `PQF_LIBCTX`, then select a complete algorithm identity and backend with `pqf_kem_fetch()`. `auto` prefers an executable host vector implementation, then scalar. Explicit unavailable backends return an error. `pqf_impl_count()` and `pqf_impl_info()` enumerate instances in the current build. Security bits are parameter target labels.

Contexts, algorithms and keys are reference counted. Operation contexts retain their algorithms and keys, so parent handles may be released after creating an operation. Keys are immutable; each thread uses its own operation context. `pqf_key_up_ref()` retains a key, `pqf_key_info()` queries its identity, and `pqf_key_has_private()` reports whether it contains private material. Backends of the same algorithm identity may share keys; keys from another identity are rejected.

The caller owns custom random callbacks and `random_user`. They must remain valid until all dependent objects finish using them and must handle concurrency. Frost's native reference AES path serializes upstream state per parameter instance; callbacks should avoid recursively invoking the same Frost instance.

## Keys, capacities and ownership

`pqf_key_generate()` creates a private-key object containing the public key. Public import checks length. Private import checks length, secret-coefficient encoding ranges and the embedded public-key hash; it does not recompute the full algebraic public/private-key relationship. Raw formats follow upstream encoding, and the caller must retain the complete algorithm identity.

`pqf_key_export_public/private(key, NULL, 0, &written)` queries the output length. Export requires sufficient capacity; private material is obtained only through the explicit private export function. The public layer rejects incorrect sizes, insufficient capacity and overlapping input/output regions.

Releasing a private key clears internal secrets. The caller clears exported secrets with `pqf_cleanse()`. Encapsulation accepts a public or private key; decapsulation requires a private key.

## Failure semantics

A correctly sized invalid ciphertext uses implicit rejection and returns `PQF_OK` with a deterministic replacement secret. Random-source failure returns `PQF_ERR_RANDOM`. Internal encapsulation failure clears ciphertext and shared-secret outputs; internal decapsulation failure clears the shared secret. Parameter and capacity failures leave caller buffers unchanged. Explicit Frost primitive failures return `PQF_ERR_INTERNAL`.

Some upstream allocation paths remain in use; comprehensive allocation-failure injection is not implemented.

## Example

[`examples/kem.c`](../../examples/kem.c) demonstrates context creation, algorithm selection, size queries, key generation, encapsulation, decapsulation and cleanup. Build it against an installation with `find_package(PQForge CONFIG)`. Applications use the shared secret with authentication and a KDF as required by their protocol. See [Build](build.md) for installation and [Provider](provider.md) for EVP integration.
