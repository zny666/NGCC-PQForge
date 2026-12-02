#include "internal.h"
#include <openssl/evp.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define REQUIRE(x) do { if (!(x)) { fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #x); exit(1); } } while (0)
typedef struct { uint64_t counter; unsigned tag; } STREAM;
static int deterministic(void *user, uint8_t *out, size_t len)
{
    STREAM *s = user;
    while (len) {
        uint8_t block[32], input[16] = {0};
        for (unsigned i = 0; i < 8; ++i) input[i] = (uint8_t)(s->counter >> (8*i));
        input[8] = (uint8_t)s->tag; ++s->counter;
        unsigned size = 0;
        if (!EVP_Digest(input, sizeof(input), block, &size, EVP_sha256(), NULL)) return -1;
        size_t n = len < size ? len : size;
        memcpy(out, block, n); out += n; len -= n;
    }
    return 0;
}
static int failing(void *user, uint8_t *out, size_t len)
{ (void)user; (void)out; (void)len; return -1; }
typedef struct { STREAM stream; int fail; } SWITCH_RNG;
static int switch_rng(void *user, uint8_t *out, size_t len)
{
    SWITCH_RNG *s = user;
    return s->fail ? -1 : deterministic(&s->stream, out, len);
}
static void error_paths(const PQF_IMPL_INFO *info)
{
    SWITCH_RNG state = {{0, 11}, 0};
    PQF_CONFIG config = {switch_rng, &state};
    PQF_LIBCTX *lib = pqf_libctx_new(&config);
    PQF_KEM *kem = NULL, *other = NULL; PQF_KEY *key = NULL, *invalid = NULL; PQF_OPCTX *op = NULL;
    REQUIRE(lib && pqf_kem_fetch(lib, info->name, info->backend, &kem) == PQF_OK);
    REQUIRE(pqf_key_generate(kem, &key) == PQF_OK);
    REQUIRE(pqf_opctx_new(kem, key, &op) == PQF_OK);
    uint8_t *ct = malloc(info->ciphertext_bytes), ss[64];
    uint8_t *sk = malloc(info->secret_key_bytes);
    size_t n;
    REQUIRE(ct && sk);
    REQUIRE(pqf_key_import_private(kem, sk, info->secret_key_bytes - 1, &invalid) == PQF_ERR_BUFFER);
    REQUIRE(pqf_key_export_private(key, sk, info->secret_key_bytes, &n) == PQF_OK);
    if (!strncmp(info->name, "mamba-frost-", 12)) {
        sk[0] = info->target_security_bits == 128 ?
            (uint8_t)((sk[0] & 0x1fu) | 0x60u) : (uint8_t)((sk[0] & 0x3fu) | 0x80u);
        REQUIRE(pqf_key_import_private(kem, sk, n, &invalid) == PQF_ERR_KEY && !invalid);
        REQUIRE(pqf_key_export_private(key, sk, info->secret_key_bytes, &n) == PQF_OK);
        sk[n - info->shared_secret_bytes - 32] ^= 1;
        REQUIRE(pqf_key_import_private(kem, sk, n, &invalid) == PQF_ERR_KEY && !invalid);
    }
    state.fail = 1;
    REQUIRE(pqf_key_generate(kem, &invalid) == PQF_ERR_RANDOM && !invalid);
    memset(ct, 0x5a, info->ciphertext_bytes); memset(ss, 0x5a, sizeof(ss));
    REQUIRE(pqf_kem_encapsulate(op, ct, info->ciphertext_bytes, ss, sizeof(ss)) == PQF_ERR_RANDOM);
    for (size_t i = 0; i < info->ciphertext_bytes; ++i) REQUIRE(ct[i] == 0);
    for (size_t i = 0; i < info->shared_secret_bytes; ++i) REQUIRE(ss[i] == 0);
    pqf_opctx_free(op); op = NULL;
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO candidate; REQUIRE(pqf_impl_info(i, &candidate) == PQF_OK);
        if (!candidate.available || !strcmp(candidate.name, info->name)) continue;
        REQUIRE(pqf_kem_fetch(lib, candidate.name, candidate.backend, &other) == PQF_OK);
        REQUIRE(pqf_opctx_new(other, key, &op) == PQF_ERR_ALGORITHM && !op);
        pqf_kem_free(other); break;
    }
    pqf_cleanse(sk, info->secret_key_bytes); free(sk); free(ct);
    pqf_key_free(key); pqf_kem_free(kem); pqf_libctx_free(lib);
}

static void differential(const PQF_IMPL_INFO *info)
{
    uint8_t *baseline = NULL;
    size_t total = info->public_key_bytes + info->secret_key_bytes +
                   info->ciphertext_bytes + info->shared_secret_bytes;
    const char *backends[] = {info->backend, info->backend};
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO candidate;
        REQUIRE(pqf_impl_info(i, &candidate) == PQF_OK);
        if (!strcmp(candidate.name, info->name) && !strcmp(candidate.backend, "scalar") &&
            candidate.available) {
            backends[0] = "scalar";
            break;
        }
    }
    for (unsigned b = 0; b < 2; ++b) {
        STREAM stream = {0, 7};
        PQF_CONFIG config = {deterministic, &stream};
        PQF_LIBCTX *lib = pqf_libctx_new(&config);
        PQF_KEM *kem = NULL; PQF_KEY *key = NULL, *imported = NULL, *public_key = NULL;
        PQF_OPCTX *op = NULL;
        REQUIRE(pqf_kem_fetch(lib, info->name, backends[b], &kem) == PQF_OK);
        REQUIRE(pqf_key_generate(kem, &key) == PQF_OK);
        uint8_t *data = calloc(1, total); REQUIRE(data);
        uint8_t *pk = data, *sk = pk + info->public_key_bytes;
        uint8_t *ct = sk + info->secret_key_bytes, *ss = ct + info->ciphertext_bytes;
        size_t n = 0;
        REQUIRE(pqf_key_export_public(key, NULL, 0, &n) == PQF_OK && n == info->public_key_bytes);
        REQUIRE(pqf_key_export_public(key, pk, info->public_key_bytes - 1, &n) == PQF_ERR_BUFFER);
        REQUIRE(pqf_key_export_public(key, pk, info->public_key_bytes, &n) == PQF_OK);
        REQUIRE(pqf_key_export_private(key, sk, info->secret_key_bytes, &n) == PQF_OK);
        REQUIRE(pqf_key_import_private(kem, sk, info->secret_key_bytes, &imported) == PQF_OK);
        REQUIRE(pqf_key_import_public(kem, pk, info->public_key_bytes, &public_key) == PQF_OK);
        REQUIRE(pqf_opctx_new(kem, public_key, &op) == PQF_OK);
        REQUIRE(pqf_kem_encapsulate(op, ct, info->ciphertext_bytes - 1, ss, info->shared_secret_bytes) == PQF_ERR_BUFFER);
        REQUIRE(pqf_kem_encapsulate(op, ct, info->ciphertext_bytes, ct, info->shared_secret_bytes) == PQF_ERR_ARGUMENT);
        REQUIRE(pqf_kem_encapsulate(op, ct, info->ciphertext_bytes, ss, info->shared_secret_bytes) == PQF_OK);
        uint8_t recovered[64]; memset(recovered, 0x5a, sizeof(recovered));
        REQUIRE(pqf_kem_decapsulate(op, ct, info->ciphertext_bytes, recovered, sizeof(recovered)) == PQF_ERR_KEY);
        pqf_opctx_free(op); op = NULL;
        REQUIRE(pqf_opctx_new(kem, imported, &op) == PQF_OK);
        REQUIRE(pqf_kem_decapsulate(op, ct, info->ciphertext_bytes - 1, recovered, sizeof(recovered)) == PQF_ERR_BUFFER);
        REQUIRE(recovered[0] == 0x5a);
        /* Release parent handles first: the live operation must retain them. */
        pqf_key_free(imported); imported = NULL; pqf_kem_free(kem); kem = NULL;
        pqf_libctx_free(lib); lib = NULL;
        REQUIRE(pqf_kem_decapsulate(op, ct, info->ciphertext_bytes, recovered, sizeof(recovered)) == PQF_OK);
        REQUIRE(!memcmp(ss, recovered, info->shared_secret_bytes));
        pqf_opctx_free(op);
        pqf_key_free(key); pqf_key_free(public_key);
        if (!b) baseline = data;
        else {
            REQUIRE(!memcmp(baseline, data, total));
            pqf_cleanse(data, total); free(data);
        }
    }
    pqf_cleanse(baseline, total); free(baseline);
}

static void *thread_test(void *name)
{
    return (void *)(intptr_t)pqf_selftest(name, "auto", 2);
}

int main(void)
{
    PQF_LIBCTX *lib = pqf_libctx_new(NULL);
    PQF_KEM *kem = NULL;
    REQUIRE(lib);
    PQF_IMPL_INFO first; REQUIRE(pqf_impl_info(0, &first) == PQF_OK);
    const char *name = first.name;
    REQUIRE(pqf_kem_fetch(lib, "unknown", "auto", &kem) == PQF_ERR_ALGORITHM && !kem);
    REQUIRE(pqf_kem_fetch(lib, name, "rvv", &kem) == PQF_ERR_UNAVAILABLE && !kem);
    REQUIRE(pqf_kem_fetch(lib, name, "typo", &kem) == PQF_ERR_UNAVAILABLE && !kem);
    REQUIRE(pqf_impl_info(pqf_impl_count(), NULL) == PQF_ERR_ARGUMENT);
    REQUIRE(pqf_key_generate(NULL, NULL) == PQF_ERR_ARGUMENT);
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO info; REQUIRE(pqf_impl_info(i, &info) == PQF_OK);
        if (!info.available) {
            REQUIRE(pqf_kem_fetch(lib, info.name, info.backend, &kem) == PQF_ERR_UNAVAILABLE);
            continue;
        }
        REQUIRE(pqf_selftest(info.name, info.backend, 2) == PQF_OK);
        differential(&info); error_paths(&info);
        printf("PASS roundtrip, rejection, import/export, lifetime, differential: %s %s\n", info.name, info.backend);
    }
    PQF_CONFIG config = {failing, NULL};
    PQF_LIBCTX *bad = pqf_libctx_new(&config);
    REQUIRE(pqf_kem_fetch(bad, name, "auto", &kem) == PQF_OK);
    PQF_KEY *key = NULL;
    REQUIRE(pqf_key_generate(kem, &key) == PQF_ERR_RANDOM && !key);
    pqf_kem_free(kem); pqf_libctx_free(bad);
    REQUIRE(pqf_kem_fetch(lib, name, "auto", &kem) == PQF_OK);
    REQUIRE(pqf_key_generate(kem, &key) == PQF_OK);
    PQF_IMPL_INFO info; pqf_kem_info(kem, &info);
    uint8_t *sk = malloc(info.secret_key_bytes); size_t n;
    REQUIRE(sk);
    REQUIRE(pqf_key_export_private(key, sk, info.secret_key_bytes, &n) == PQF_OK);
    PQF_KEY *invalid = NULL;
    sk[0] = (uint8_t)((sk[0] & ~3u) | 2u);
    REQUIRE(pqf_key_import_private(kem, sk, n, &invalid) == PQF_ERR_KEY && !invalid);
    REQUIRE(pqf_key_export_private(key, sk, info.secret_key_bytes, &n) == PQF_OK);
    sk[info.secret_key_bytes - 65] ^= 1;
    REQUIRE(pqf_key_import_private(kem, sk, n, &invalid) == PQF_ERR_KEY && !invalid);
    pqf_cleanse(sk, n); free(sk);
    pqf_key_free(key); pqf_kem_free(kem); pqf_libctx_free(lib);
    pthread_t threads[4];
    const char *thread_names[4] = {name, name, name, name};
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO candidate; REQUIRE(pqf_impl_info(i, &candidate) == PQF_OK);
        if (candidate.available && !strncmp(candidate.name, "mamba-frost-", 12)) {
            thread_names[1] = candidate.name; thread_names[3] = candidate.name; break;
        }
    }
    for (size_t i = 0; i < 4; ++i) REQUIRE(!pthread_create(&threads[i], NULL, thread_test, (void *)thread_names[i]));
    for (size_t i = 0; i < 4; ++i) { void *status; REQUIRE(!pthread_join(threads[i], &status)); REQUIRE(!status); }
    puts("PASS random failure, malformed private keys, four-thread isolation");
    return 0;
}
