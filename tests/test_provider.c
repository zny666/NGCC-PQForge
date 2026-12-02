#include <pqforge/crypto.h>
#include <pqforge/provider.h>
#include <openssl/core_names.h>
#include <openssl/err.h>
#include <openssl/evp.h>
#include <openssl/params.h>
#include <openssl/provider.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #x); ERR_print_errors_fp(stderr); exit(1); } } while (0)

static void params_free(OSSL_PARAM *params)
{
    if (params) {
        OSSL_PARAM *p = OSSL_PARAM_locate(params, OSSL_PKEY_PARAM_PRIV_KEY);
        if (p && p->data) pqf_cleanse(p->data, p->data_size);
        OSSL_PARAM_free(params);
    }
}
static EVP_PKEY *import_key(OSSL_LIB_CTX *lib, const char *name, uint8_t *pk, size_t pklen,
                            uint8_t *sk, size_t sklen)
{
    EVP_PKEY_CTX *ctx = EVP_PKEY_CTX_new_from_name(lib, name, "provider=pqforge");
    EVP_PKEY *key = NULL;
    OSSL_PARAM params[3]; size_t count = 0;
    if (pk) params[count++] = OSSL_PARAM_construct_octet_string(OSSL_PKEY_PARAM_PUB_KEY, pk, pklen);
    if (sk) params[count++] = OSSL_PARAM_construct_octet_string(OSSL_PKEY_PARAM_PRIV_KEY, sk, sklen);
    params[count] = OSSL_PARAM_construct_end();
    CHECK(ctx && EVP_PKEY_fromdata_init(ctx) == 1);
    if (EVP_PKEY_fromdata(ctx, &key, sk ? EVP_PKEY_KEYPAIR : EVP_PKEY_PUBLIC_KEY, params) != 1)
        CHECK(!key);
    EVP_PKEY_CTX_free(ctx); return key;
}
static void select_backend(EVP_PKEY_CTX *ctx, const char *backend)
{
    OSSL_PARAM params[] = {
        OSSL_PARAM_construct_utf8_string(PQF_PARAM_BACKEND, (char *)backend, 0),
        OSSL_PARAM_construct_end()
    };
    CHECK(EVP_PKEY_CTX_set_params(ctx, params) == 1);
}
static void actual_backend(EVP_PKEY_CTX *ctx, const char *expected)
{
    char backend[16];
    OSSL_PARAM params[] = {
        OSSL_PARAM_construct_utf8_string(PQF_PARAM_ACTUAL_BACKEND, backend, sizeof(backend)),
        OSSL_PARAM_construct_end()
    };
    CHECK(EVP_PKEY_CTX_get_params(ctx, params) == 1 && !strcmp(backend, expected));
}
static void one_impl(OSSL_LIB_CTX *ssl, const PQF_IMPL_INFO *info)
{
    PQF_LIBCTX *lib = pqf_libctx_new(NULL);
    PQF_KEM *kem = NULL; PQF_KEY *key = NULL, *generated_native = NULL; PQF_OPCTX *native = NULL;
    CHECK(lib && pqf_kem_fetch(lib, info->name, info->backend, &kem) == PQF_OK);
    CHECK(pqf_key_generate(kem, &key) == PQF_OK && pqf_opctx_new(kem, key, &native) == PQF_OK);
    size_t n = 0;
    uint8_t *pk = malloc(info->public_key_bytes), *sk = malloc(info->secret_key_bytes);
    uint8_t *ct = malloc(info->ciphertext_bytes);
    uint8_t ss[64], recovered[64], rejected[64], again[64];
    CHECK(pk && sk && ct);
    CHECK(pqf_key_export_public(key, pk, info->public_key_bytes, &n) == PQF_OK);
    CHECK(pqf_key_export_private(key, sk, info->secret_key_bytes, &n) == PQF_OK);
    EVP_PKEY *pub = import_key(ssl, info->name, pk, info->public_key_bytes, NULL, 0);
    EVP_PKEY *priv = import_key(ssl, info->name, pk, info->public_key_bytes, sk, info->secret_key_bytes);
    CHECK(pub && priv && EVP_PKEY_eq(pub, priv) == 1);
    EVP_PKEY_CTX *checker = EVP_PKEY_CTX_new_from_pkey(ssl, priv, "provider=pqforge");
    CHECK(checker && EVP_PKEY_public_check(checker) == 1);
    CHECK(EVP_PKEY_private_check(checker) <= 0 && ERR_peek_error());
    ERR_clear_error(); EVP_PKEY_CTX_free(checker);
    EVP_PKEY *duplicate_key = EVP_PKEY_dup(priv); CHECK(duplicate_key && EVP_PKEY_eq(priv, duplicate_key) == 1);
    OSSL_PARAM *exported = NULL;
    CHECK(EVP_PKEY_todata(pub, EVP_PKEY_PUBLIC_KEY, &exported) == 1);
    CHECK(!OSSL_PARAM_locate(exported, OSSL_PKEY_PARAM_PRIV_KEY));
    CHECK(OSSL_PARAM_locate(exported, OSSL_PKEY_PARAM_PUB_KEY)->data_size == info->public_key_bytes);
    params_free(exported); exported = NULL;
    CHECK(EVP_PKEY_todata(priv, EVP_PKEY_KEYPAIR, &exported) == 1);
    OSSL_PARAM *secret_param = OSSL_PARAM_locate(exported, OSSL_PKEY_PARAM_PRIV_KEY);
    CHECK(secret_param && secret_param->data_size == info->secret_key_bytes &&
          !memcmp(secret_param->data, sk, info->secret_key_bytes));
    params_free(exported);
    EVP_PKEY_CTX *enc = EVP_PKEY_CTX_new_from_pkey(ssl, pub, "provider=pqforge");
    EVP_PKEY_CTX *dec = EVP_PKEY_CTX_new_from_pkey(ssl, duplicate_key, "provider=pqforge");
    CHECK(enc && dec && EVP_PKEY_encapsulate_init(enc, NULL) == 1 && EVP_PKEY_decapsulate_init(dec, NULL) == 1);
    select_backend(enc, info->backend); select_backend(dec, info->backend);
    actual_backend(enc, info->backend); actual_backend(dec, info->backend);
    /* EVP -> native. Queries have no output side effects. */
    size_t ctlen, sslen;
    CHECK(EVP_PKEY_encapsulate(enc, NULL, &ctlen, NULL, &sslen) == 1);
    CHECK(ctlen == info->ciphertext_bytes && sslen == info->shared_secret_bytes);
    memset(ct, 0x5a, ctlen); memset(ss, 0x5a, sizeof(ss));
    size_t short_ct = ctlen - 1, cap = sizeof(ss);
    CHECK(EVP_PKEY_encapsulate(enc, ct, &short_ct, ss, &cap) <= 0);
    CHECK(ct[0] == 0x5a && ss[0] == 0x5a); ERR_clear_error();
    cap = sizeof(ss);
    CHECK(EVP_PKEY_encapsulate(enc, ct, &ctlen, ss, &cap) == 1);
    CHECK(pqf_kem_decapsulate(native, ct, ctlen, recovered, sizeof(recovered)) == PQF_OK);
    CHECK(!memcmp(ss, recovered, sslen));
    /* Native -> EVP, including retained duplicated contexts. */
    CHECK(pqf_kem_encapsulate(native, ct, ctlen, ss, sizeof(ss)) == PQF_OK);
    cap = 0;
    CHECK(EVP_PKEY_decapsulate(dec, NULL, &cap, ct, ctlen) == 1 && cap == sslen);
    cap = sslen - 1; memset(recovered, 0x5a, sizeof(recovered));
    CHECK(EVP_PKEY_decapsulate(dec, recovered, &cap, ct, ctlen) <= 0 && recovered[0] == 0x5a);
    ERR_clear_error();
    cap = sizeof(recovered);
    CHECK(EVP_PKEY_decapsulate(dec, recovered, &cap, ct, ctlen-1) <= 0 && recovered[0] == 0x5a);
    ERR_clear_error();
    EVP_PKEY_CTX *copy = EVP_PKEY_CTX_dup(dec); CHECK(copy);
    EVP_PKEY_CTX_free(dec); dec = copy;
    EVP_PKEY_free(duplicate_key); EVP_PKEY_free(priv); EVP_PKEY_free(pub);
    cap = sizeof(recovered);
    CHECK(EVP_PKEY_decapsulate(dec, recovered, &cap, ct, ctlen) == 1 && !memcmp(ss, recovered, sslen));
    ct[0] ^= 1; cap = sizeof(rejected);
    CHECK(EVP_PKEY_decapsulate(dec, rejected, &cap, ct, ctlen) == 1);
    cap = sizeof(again);
    CHECK(EVP_PKEY_decapsulate(dec, again, &cap, ct, ctlen) == 1);
    CHECK(memcmp(ss, rejected, sslen) && !memcmp(rejected, again, sslen));
    CHECK(pqf_kem_decapsulate(native, ct, ctlen, recovered, sizeof(recovered)) == PQF_OK);
    CHECK(!memcmp(rejected, recovered, sslen));
    OSSL_PARAM unavailable[] = {
        OSSL_PARAM_construct_utf8_string(PQF_PARAM_BACKEND, "rvv", 0), OSSL_PARAM_construct_end()
    };
    CHECK(EVP_PKEY_CTX_set_params(dec, unavailable) <= 0 && ERR_peek_error());
    ERR_clear_error(); actual_backend(dec, info->backend);
    OSSL_PARAM bad_type[] = {OSSL_PARAM_construct_int(PQF_PARAM_BACKEND, &(int){1}), OSSL_PARAM_construct_end()};
    CHECK(EVP_PKEY_CTX_set_params(dec, bad_type) <= 0); ERR_clear_error();
    actual_backend(dec, info->backend);
    OSSL_PARAM bad_name[] = {OSSL_PARAM_construct_utf8_string(PQF_PARAM_BACKEND, "typo", 0), OSSL_PARAM_construct_end()};
    CHECK(EVP_PKEY_CTX_set_params(dec, bad_name) <= 0); ERR_clear_error();
    actual_backend(dec, info->backend);
    OSSL_PARAM mode[] = {OSSL_PARAM_construct_utf8_string(OSSL_KEM_PARAM_OPERATION, "RSASVE", 0), OSSL_PARAM_construct_end()};
    CHECK(EVP_PKEY_CTX_set_params(dec, mode) <= 0); ERR_clear_error();
    /* EVP key generation -> native raw import. */
    EVP_PKEY_CTX *generator = EVP_PKEY_CTX_new_from_name(ssl, info->name, "provider=pqforge");
    EVP_PKEY *generated = NULL;
    CHECK(generator && EVP_PKEY_keygen_init(generator) == 1);
    select_backend(generator, info->backend);
    CHECK(EVP_PKEY_generate(generator, &generated) == 1);
    char generated_backend[16];
    CHECK(EVP_PKEY_get_utf8_string_param(generated, PQF_PARAM_ACTUAL_BACKEND, generated_backend,
                                         sizeof(generated_backend), &n) == 1 &&
          !strcmp(generated_backend, info->backend));
    EVP_PKEY *generated_copy = EVP_PKEY_dup(generated);
    CHECK(generated_copy && EVP_PKEY_get_utf8_string_param(generated_copy, PQF_PARAM_ACTUAL_BACKEND,
          generated_backend, sizeof(generated_backend), &n) == 1 && !strcmp(generated_backend, info->backend));
    EVP_PKEY_free(generated_copy);
    EVP_PKEY_CTX_free(generator);
    CHECK(EVP_PKEY_get_octet_string_param(generated, OSSL_PKEY_PARAM_PRIV_KEY, sk, info->secret_key_bytes, &n) == 1);
    CHECK(pqf_key_import_private(kem, sk, n, &generated_native) == PQF_OK);
    pqf_opctx_free(native); native = NULL;
    CHECK(pqf_opctx_new(kem, generated_native, &native) == PQF_OK);
    EVP_PKEY_CTX *generated_enc = EVP_PKEY_CTX_new_from_pkey(ssl, generated, "provider=pqforge");
    CHECK(generated_enc && EVP_PKEY_encapsulate_init(generated_enc, mode) <= 0);
    ERR_clear_error();
    CHECK(generated_enc && EVP_PKEY_encapsulate_init(generated_enc, NULL) == 1);
    select_backend(generated_enc, info->backend);
    ctlen = info->ciphertext_bytes; cap = sizeof(ss);
    CHECK(EVP_PKEY_encapsulate(generated_enc, ct, &ctlen, ss, &cap) == 1);
    CHECK(pqf_kem_decapsulate(native, ct, ctlen, recovered, sizeof(recovered)) == PQF_OK &&
          !memcmp(ss, recovered, sslen));
    /* Length and embedded public-key consistency errors propagate through EVP. */
    CHECK(!import_key(ssl, info->name, NULL, 0, sk, n-1)); ERR_clear_error();
    pk[0] ^= 1;
    CHECK(!import_key(ssl, info->name, pk, info->public_key_bytes, sk, n)); ERR_clear_error();
    EVP_PKEY_CTX_free(generated_enc); EVP_PKEY_free(generated);
    EVP_PKEY_CTX_free(enc); EVP_PKEY_CTX_free(dec);
    pqf_opctx_free(native); pqf_key_free(key); pqf_key_free(generated_native); pqf_kem_free(kem); pqf_libctx_free(lib);
    pqf_cleanse(sk, info->secret_key_bytes); free(sk); free(pk); free(ct);
    pqf_cleanse(ss, sizeof(ss)); pqf_cleanse(recovered, sizeof(recovered));
    printf("PASS EVP/native interoperability, generation, buffers, rejection, duplication: %s %s\n",
           info->name, info->backend);
}
typedef struct { EVP_PKEY_CTX *enc, *dec; PQF_IMPL_INFO info; } THREAD;
static void *thread_roundtrip(void *user)
{
    THREAD *t = user;
    EVP_PKEY_CTX *enc = t->enc, *dec = t->dec;
    uint8_t *ct = malloc(t->info.ciphertext_bytes), ss[64], recovered[64];
    CHECK(enc && dec && ct);
    for (unsigned i = 0; i < 3; ++i) {
        size_t ctlen = t->info.ciphertext_bytes, sslen = sizeof(ss), n = sizeof(recovered);
        CHECK(EVP_PKEY_encapsulate(enc, ct, &ctlen, ss, &sslen) == 1);
        CHECK(EVP_PKEY_decapsulate(dec, recovered, &n, ct, ctlen) == 1 && n == sslen &&
              !memcmp(ss, recovered, n));
    }
    free(ct); pqf_cleanse(ss, sizeof(ss)); pqf_cleanse(recovered, sizeof(recovered));
    EVP_PKEY_CTX_free(enc); EVP_PKEY_CTX_free(dec); return NULL;
}
static void lifecycle(const char *directory, const char *name)
{
    OSSL_LIB_CTX *ssl = OSSL_LIB_CTX_new();
    CHECK(ssl && OSSL_PROVIDER_set_default_search_path(ssl, directory));
    OSSL_PROVIDER *defaults = OSSL_PROVIDER_load(ssl, "default"), *provider = OSSL_PROVIDER_load(ssl, "pqforge");
    CHECK(defaults && provider);
    EVP_PKEY_CTX *g = EVP_PKEY_CTX_new_from_name(ssl, name, "provider=pqforge");
    EVP_PKEY *key = NULL;
    CHECK(g && EVP_PKEY_keygen_init(g) == 1 && EVP_PKEY_generate(g, &key) == 1);
    EVP_PKEY_CTX_free(g);
    PQF_LIBCTX *lib = pqf_libctx_new(NULL); PQF_KEM *kem = NULL;
    PQF_IMPL_INFO info;
    CHECK(pqf_kem_fetch(lib, name, "auto", &kem) == PQF_OK && pqf_kem_info(kem, &info) == PQF_OK);
    pqf_kem_free(kem); pqf_libctx_free(lib);
    THREAD tasks[4];
    for (unsigned i = 0; i < 4; ++i) {
        tasks[i].info = info;
        tasks[i].enc = EVP_PKEY_CTX_new_from_pkey(ssl, key, "provider=pqforge");
        tasks[i].dec = EVP_PKEY_CTX_new_from_pkey(ssl, key, "provider=pqforge");
        CHECK(tasks[i].enc && tasks[i].dec && EVP_PKEY_encapsulate_init(tasks[i].enc, NULL) == 1 &&
              EVP_PKEY_decapsulate_init(tasks[i].dec, NULL) == 1);
    }
    /* Existing methods retain pqforge. Keep default loaded for new thread DRBGs;
     * unloading a provider removes it from subsequent algorithm fetches. */
    OSSL_PROVIDER_unload(provider); EVP_PKEY_free(key);
    pthread_t threads[4];
    for (unsigned i = 0; i < 4; ++i) CHECK(!pthread_create(&threads[i], NULL, thread_roundtrip, &tasks[i]));
    for (unsigned i = 0; i < 4; ++i) CHECK(!pthread_join(threads[i], NULL));
    OSSL_PROVIDER_unload(defaults); OSSL_LIB_CTX_free(ssl);
    printf("PASS shared key, four-thread EVP contexts, provider handle lifetime: %s\n", name);
}
static void host_random_failure(const char *directory, const char *name)
{
    OSSL_LIB_CTX *ssl = OSSL_LIB_CTX_new();
    CHECK(ssl && OSSL_PROVIDER_set_default_search_path(ssl, directory));
    /* Loading null suppresses fallback loading of default in this host context. */
    OSSL_PROVIDER *null = OSSL_PROVIDER_load(ssl, "null"), *provider = OSSL_PROVIDER_load(ssl, "pqforge");
    CHECK(null && provider);
    EVP_PKEY_CTX *g = EVP_PKEY_CTX_new_from_name(ssl, name, "provider=pqforge");
    EVP_PKEY *key = NULL;
    CHECK(g && EVP_PKEY_keygen_init(g) == 1 && EVP_PKEY_generate(g, &key) <= 0 && !key && ERR_peek_error());
    ERR_clear_error(); EVP_PKEY_CTX_free(g);
    OSSL_PROVIDER_unload(provider); OSSL_PROVIDER_unload(null); OSSL_LIB_CTX_free(ssl);
    printf("PASS failure when host random service is unavailable: %s\n", name);
}
int main(int argc, char **argv)
{
    if (argc != 2) return 2;
    OSSL_LIB_CTX *lib = OSSL_LIB_CTX_new();
    CHECK(lib && OSSL_PROVIDER_set_default_search_path(lib, argv[1]) == 1);
    OSSL_PROVIDER *defaults = OSSL_PROVIDER_load(lib, "default"), *provider = OSSL_PROVIDER_load(lib, "pqforge");
    CHECK(defaults && provider);
    char *name = NULL; int status = 0;
    OSSL_PARAM info[] = {
        OSSL_PARAM_construct_utf8_ptr(OSSL_PROV_PARAM_NAME, &name, 0),
        OSSL_PARAM_construct_int(OSSL_PROV_PARAM_STATUS, &status), OSSL_PARAM_construct_end()
    };
    CHECK(OSSL_PROVIDER_get_params(provider, info) == 1 && status == 1 && !strcmp(name, "PQForge"));
    CHECK(!EVP_PKEY_CTX_new_from_name(lib, "unknown", "provider=pqforge")); ERR_clear_error();
    size_t tested = 0;
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO impl; CHECK(pqf_impl_info(i, &impl) == PQF_OK);
        if (!impl.available) continue;
        one_impl(lib, &impl); ++tested;
    }
    CHECK(tested);
    OSSL_PROVIDER_unload(provider); OSSL_PROVIDER_unload(defaults); OSSL_LIB_CTX_free(lib);
    puts("PASS Provider metadata and isolated OpenSSL library context");
    PQF_IMPL_INFO first; CHECK(pqf_impl_info(0, &first) == PQF_OK);
    lifecycle(argv[1], first.name);
    host_random_failure(argv[1], first.name);
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO impl; CHECK(pqf_impl_info(i, &impl) == PQF_OK);
        if (!strncmp(impl.name, "mamba-frost-", 12)) {
            lifecycle(argv[1], impl.name); host_random_failure(argv[1], impl.name); break;
        }
    }
    return 0;
}
