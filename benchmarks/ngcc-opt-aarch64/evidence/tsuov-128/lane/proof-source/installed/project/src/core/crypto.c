#include "internal.h"
#include "registry.h"
#include <stdatomic.h>
#include <stdlib.h>
#include <string.h>

struct pqf_libctx { atomic_uint refs; PQF_RANDOM_FN rng; void *user; };
struct pqf_kem { atomic_uint refs; PQF_LIBCTX *ctx; const PQF_IMPL *impl; };
struct pqf_key { atomic_uint refs; const PQF_IMPL *impl; uint8_t *pk, *sk; };
struct pqf_opctx { PQF_KEM *kem; PQF_KEY *key; };

const char *pqf_version(void) { return PQF_VERSION; }
const char *pqf_error_string(int e)
{
    switch (e) {
    case PQF_OK: return "success";
    case PQF_ERR_ARGUMENT: return "invalid argument";
    case PQF_ERR_MEMORY: return "allocation failed";
    case PQF_ERR_UNAVAILABLE: return "requested implementation unavailable";
    case PQF_ERR_BUFFER: return "buffer capacity or input length mismatch";
    case PQF_ERR_RANDOM: return "random source failed";
    case PQF_ERR_KEY: return "invalid key or private key required";
    case PQF_ERR_ALGORITHM: return "algorithm identity mismatch";
    case PQF_ERR_INTERNAL: return "algorithm operation failed";
    default: return "unknown error";
    }
}

PQF_LIBCTX *pqf_libctx_new(const PQF_CONFIG *config)
{
    if (config && !config->random && config->random_user) return NULL;
    PQF_LIBCTX *ctx = calloc(1, sizeof(*ctx));
    if (!ctx) return NULL;
    atomic_init(&ctx->refs, 1);
    ctx->rng = config && config->random ? config->random : pqf_system_random;
    ctx->user = config ? config->random_user : NULL;
    return ctx;
}
void pqf_libctx_free(PQF_LIBCTX *ctx)
{
    if (ctx && atomic_fetch_sub(&ctx->refs, 1) == 1) free(ctx);
}
size_t pqf_impl_count(void) { return PQF_REGISTRY_COUNT; }
int pqf_impl_info(size_t index, PQF_IMPL_INFO *info)
{
    if (!info || index >= PQF_REGISTRY_COUNT) return PQF_ERR_ARGUMENT;
    *info = pqf_registry[index]()->info;
    info->available = pqf_backend_available(info->backend);
    return PQF_OK;
}

int pqf_kem_fetch(PQF_LIBCTX *ctx, const char *name, const char *backend, PQF_KEM **out)
{
    if (!out) return PQF_ERR_ARGUMENT;
    *out = NULL;
    if (!ctx || !name || !backend) return PQF_ERR_ARGUMENT;
    const PQF_IMPL *chosen = NULL;
    int found = 0;
    for (size_t i = 0; i < PQF_REGISTRY_COUNT; ++i) {
        const PQF_IMPL *impl = pqf_registry[i]();
        if (strcmp(name, impl->info.name)) continue;
        found = 1;
        if (!strcmp(backend, "auto")) {
            if (pqf_backend_available(impl->info.backend) &&
                (!chosen || (!strcmp(chosen->info.backend, "scalar") &&
                             strcmp(impl->info.backend, "scalar")))) chosen = impl;
        } else if (!strcmp(backend, impl->info.backend) && pqf_backend_available(backend)) chosen = impl;
    }
    if (!chosen) return found ? PQF_ERR_UNAVAILABLE : PQF_ERR_ALGORITHM;
    PQF_KEM *kem = calloc(1, sizeof(*kem));
    if (!kem) return PQF_ERR_MEMORY;
    atomic_init(&kem->refs, 1);
    atomic_fetch_add(&ctx->refs, 1);
    kem->ctx = ctx; kem->impl = chosen; *out = kem;
    return PQF_OK;
}
int pqf_kem_info(const PQF_KEM *kem, PQF_IMPL_INFO *info)
{
    if (!kem || !info) return PQF_ERR_ARGUMENT;
    *info = kem->impl->info; info->available = 1;
    return PQF_OK;
}
void pqf_kem_free(PQF_KEM *kem)
{
    if (kem && atomic_fetch_sub(&kem->refs, 1) == 1) {
        pqf_libctx_free(kem->ctx); free(kem);
    }
}
static PQF_KEY *new_key(const PQF_IMPL *impl, int private_key)
{
    PQF_KEY *key = calloc(1, sizeof(*key));
    if (!key) return NULL;
    atomic_init(&key->refs, 1); key->impl = impl;
    key->pk = malloc(impl->info.public_key_bytes);
    if (private_key) key->sk = malloc(impl->info.secret_key_bytes);
    if (!key->pk || (private_key && !key->sk)) { pqf_key_free(key); return NULL; }
    return key;
}
int pqf_key_generate(PQF_KEM *kem, PQF_KEY **out)
{
    if (!out) return PQF_ERR_ARGUMENT;
    *out = NULL;
    if (!kem) return PQF_ERR_ARGUMENT;
    PQF_KEY *key = new_key(kem->impl, 1);
    if (!key) return PQF_ERR_MEMORY;
    int status = kem->impl->keygen(kem->ctx->rng, kem->ctx->user, key->pk, key->sk);
    if (status) {
        pqf_key_free(key); return status;
    }
    *out = key; return PQF_OK;
}
int pqf_key_import_public(PQF_KEM *kem, const uint8_t *data, size_t len, PQF_KEY **out)
{
    if (!out) return PQF_ERR_ARGUMENT;
    *out = NULL;
    if (!kem || !data) return PQF_ERR_ARGUMENT;
    if (len != kem->impl->info.public_key_bytes) return PQF_ERR_BUFFER;
    PQF_KEY *key = new_key(kem->impl, 0);
    if (!key) return PQF_ERR_MEMORY;
    memcpy(key->pk, data, len); *out = key; return PQF_OK;
}
int pqf_key_import_private(PQF_KEM *kem, const uint8_t *data, size_t len, PQF_KEY **out)
{
    if (!out) return PQF_ERR_ARGUMENT;
    *out = NULL;
    if (!kem || !data) return PQF_ERR_ARGUMENT;
    if (len != kem->impl->info.secret_key_bytes) return PQF_ERR_BUFFER;
    if (kem->impl->validate_private(data)) return PQF_ERR_KEY;
    PQF_KEY *key = new_key(kem->impl, 1);
    if (!key) return PQF_ERR_MEMORY;
    memcpy(key->sk, data, len);
    memcpy(key->pk, data + kem->impl->public_key_offset, kem->impl->info.public_key_bytes);
    *out = key; return PQF_OK;
}
static int export_data(const uint8_t *data, size_t len, uint8_t *out, size_t cap, size_t *written)
{
    if (!written) return PQF_ERR_ARGUMENT;
    *written = len;
    if (!data) return PQF_ERR_KEY;
    if (!out) return cap == 0 ? PQF_OK : PQF_ERR_ARGUMENT;
    if (cap < len) return PQF_ERR_BUFFER;
    memcpy(out, data, len); return PQF_OK;
}
int pqf_key_export_public(const PQF_KEY *key, uint8_t *out, size_t cap, size_t *written)
{
    return key ? export_data(key->pk, key->impl->info.public_key_bytes, out, cap, written) : PQF_ERR_ARGUMENT;
}
int pqf_key_export_private(const PQF_KEY *key, uint8_t *out, size_t cap, size_t *written)
{
    return key ? export_data(key->sk, key->impl->info.secret_key_bytes, out, cap, written) : PQF_ERR_ARGUMENT;
}
void pqf_key_free(PQF_KEY *key)
{
    if (key && atomic_fetch_sub(&key->refs, 1) == 1) {
        if (key->sk) { pqf_cleanse(key->sk, key->impl->info.secret_key_bytes); free(key->sk); }
        free(key->pk); free(key);
    }
}
int pqf_key_up_ref(PQF_KEY *key)
{
    if (!key) return PQF_ERR_ARGUMENT;
    atomic_fetch_add(&key->refs, 1);
    return PQF_OK;
}
int pqf_key_info(const PQF_KEY *key, PQF_IMPL_INFO *info)
{
    if (!key || !info) return PQF_ERR_ARGUMENT;
    *info = key->impl->info;
    info->available = pqf_backend_available(info->backend);
    return PQF_OK;
}
int pqf_key_has_private(const PQF_KEY *key) { return key && key->sk != NULL; }
int pqf_opctx_new(PQF_KEM *kem, PQF_KEY *key, PQF_OPCTX **out)
{
    if (!out) return PQF_ERR_ARGUMENT;
    *out = NULL;
    if (!kem || !key) return PQF_ERR_ARGUMENT;
    if (strcmp(kem->impl->info.name, key->impl->info.name)) return PQF_ERR_ALGORITHM;
    PQF_OPCTX *op = calloc(1, sizeof(*op));
    if (!op) return PQF_ERR_MEMORY;
    atomic_fetch_add(&kem->refs, 1); atomic_fetch_add(&key->refs, 1);
    op->kem = kem; op->key = key; *out = op; return PQF_OK;
}
void pqf_opctx_free(PQF_OPCTX *op)
{
    if (op) { pqf_kem_free(op->kem); pqf_key_free(op->key); free(op); }
}
static int overlaps(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x <= y ? y - x < an : x - y < bn;
}
int pqf_kem_encapsulate(PQF_OPCTX *op, uint8_t *ct, size_t ct_cap, uint8_t *ss, size_t ss_cap)
{
    if (!op || !ct || !ss) return PQF_ERR_ARGUMENT;
    const PQF_IMPL *impl = op->kem->impl;
    if (ct_cap < impl->info.ciphertext_bytes || ss_cap < impl->info.shared_secret_bytes) return PQF_ERR_BUFFER;
    if (overlaps(ct, impl->info.ciphertext_bytes, ss, impl->info.shared_secret_bytes)) return PQF_ERR_ARGUMENT;
    int status = impl->encaps(op->kem->ctx->rng, op->kem->ctx->user, op->key->pk, ct, ss);
    if (status) {
        pqf_cleanse(ct, impl->info.ciphertext_bytes); pqf_cleanse(ss, impl->info.shared_secret_bytes);
        return status;
    }
    return PQF_OK;
}
int pqf_kem_decapsulate(PQF_OPCTX *op, const uint8_t *ct, size_t ct_len, uint8_t *ss, size_t ss_cap)
{
    if (!op || !ct || !ss) return PQF_ERR_ARGUMENT;
    const PQF_IMPL *impl = op->kem->impl;
    if (!op->key->sk) return PQF_ERR_KEY;
    if (ct_len != impl->info.ciphertext_bytes || ss_cap < impl->info.shared_secret_bytes) return PQF_ERR_BUFFER;
    if (overlaps(ct, ct_len, ss, impl->info.shared_secret_bytes)) return PQF_ERR_ARGUMENT;
    int status = impl->decaps(op->key->sk, ct, ss);
    if (status) pqf_cleanse(ss, impl->info.shared_secret_bytes);
    return status;
}
