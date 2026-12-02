/* OpenSSL 3 KEYMGMT/KEM adapter. All cryptographic operations use libpqforge. */
#include <pqforge/crypto.h>
#include <pqforge/provider.h>
#include <openssl/core.h>
#include <openssl/core_dispatch.h>
#include <openssl/core_names.h>
#include <openssl/crypto.h>
#include <openssl/params.h>
#include <openssl/rand.h>
#include <stdarg.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    const OSSL_CORE_HANDLE *handle;
    OSSL_FUNC_core_new_error_fn *new_error;
    OSSL_FUNC_core_vset_error_fn *set_error;
    OSSL_LIB_CTX *child;
    PQF_LIBCTX *lib;
} PROVIDER;
typedef struct { PROVIDER *prov; const char *name; PQF_IMPL_INFO info; PQF_KEY *key; } KEY;
typedef struct { PROVIDER *prov; const char *name; char backend[16]; int selection; } GENERATOR;
typedef struct {
    PROVIDER *prov;
    PQF_KEY *key;
    PQF_KEM *kem;
    PQF_OPCTX *op;
    PQF_IMPL_INFO info;
    char backend[16];
    int mode;
} OPERATION;

static int fail(PROVIDER *p, const char *format, ...)
{
    if (p && p->new_error && p->set_error) {
        va_list args; va_start(args, format);
        p->new_error(p->handle); p->set_error(p->handle, 1, format, args);
        va_end(args);
    }
    return 0;
}
static int random_host(void *user, uint8_t *out, size_t n)
{ return RAND_bytes_ex(((PROVIDER *)user)->child, out, n, 0) == 1 ? 0 : -1; }
static int backend_params(PROVIDER *p, const OSSL_PARAM params[], char backend[16])
{
    if (!params) return 1;
    const OSSL_PARAM *value = OSSL_PARAM_locate_const(params, PQF_PARAM_BACKEND);
    if (!value) return 1;
    char *target = backend;
    if (!OSSL_PARAM_get_utf8_string(value, &target, 16))
        return fail(p, "backend must be a UTF-8 string shorter than 16 bytes");
    const char *known[] = {"auto", "scalar", "neon", "avx2", "rvv"};
    for (size_t i = 0; i < sizeof(known)/sizeof(known[0]); ++i)
        if (!strcmp(backend, known[i])) return 1;
    return fail(p, "unknown backend: %s", backend);
}
static int set_string(OSSL_PARAM params[], const char *name, const char *value)
{
    OSSL_PARAM *p = OSSL_PARAM_locate(params, name);
    return !p || OSSL_PARAM_set_utf8_string(p, value);
}
static int set_size(OSSL_PARAM params[], const char *name, size_t value)
{
    OSSL_PARAM *p = OSSL_PARAM_locate(params, name);
    return !p || OSSL_PARAM_set_size_t(p, value);
}
static int set_int(OSSL_PARAM params[], const char *name, int value)
{
    OSSL_PARAM *p = OSSL_PARAM_locate(params, name);
    return !p || OSSL_PARAM_set_int(p, value);
}
static KEY *key_new(PROVIDER *p, const char *name)
{
    KEY *key = calloc(1, sizeof(*key)); PQF_KEM *kem = NULL;
    if (!key) { fail(p, "key allocation failed"); return NULL; }
    int rc = pqf_kem_fetch(p->lib, name, "auto", &kem);
    if (rc) { free(key); fail(p, "%s", pqf_error_string(rc)); return NULL; }
    key->prov = p; key->name = name;
    pqf_kem_info(kem, &key->info); pqf_kem_free(kem);
    return key;
}
static void key_free(void *data)
{
    KEY *key = data;
    if (key) { pqf_key_free(key->key); free(key); }
}
static int key_has(const void *data, int selection)
{
    const KEY *key = data;
    if (!key) return 0;
    if ((selection & OSSL_KEYMGMT_SELECT_PUBLIC_KEY) && !key->key) return 0;
    if ((selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY) && !pqf_key_has_private(key->key)) return 0;
    return 1;
}
static int key_validate(const void *data, int selection, int checktype)
{
    const KEY *key = data;
    if (!key_has(data, selection)) return 0;
    if ((selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY) && checktype == OSSL_KEYMGMT_VALIDATE_FULL_CHECK)
        return fail(key->prov, "full algebraic private-key validation is not implemented");
    return 1; /* Import checks the raw format, coefficient ranges and embedded hash. */
}
static const OSSL_PARAM key_types[] = {
    OSSL_PARAM_octet_string(OSSL_PKEY_PARAM_PUB_KEY, NULL, 0),
    OSSL_PARAM_octet_string(OSSL_PKEY_PARAM_PRIV_KEY, NULL, 0), OSSL_PARAM_END
};
static const OSSL_PARAM *key_import_types(int selection)
{ return selection & OSSL_KEYMGMT_SELECT_KEYPAIR ? key_types : NULL; }
static int key_import(void *data, int selection, const OSSL_PARAM params[])
{
    KEY *key = data; PQF_KEM *kem = NULL; PQF_KEY *imported = NULL;
    if (!key || !params || !(selection & OSSL_KEYMGMT_SELECT_KEYPAIR)) return 0;
    const OSSL_PARAM *pub = OSSL_PARAM_locate_const(params, OSSL_PKEY_PARAM_PUB_KEY);
    const OSSL_PARAM *priv = OSSL_PARAM_locate_const(params, OSSL_PKEY_PARAM_PRIV_KEY);
    if ((pub && (pub->data_type != OSSL_PARAM_OCTET_STRING || !pub->data)) ||
        (priv && (priv->data_type != OSSL_PARAM_OCTET_STRING || !priv->data)))
        return fail(key->prov, "raw keys must be octet strings");
    int rc = pqf_kem_fetch(key->prov->lib, key->name, "auto", &kem);
    if (rc) return fail(key->prov, "%s", pqf_error_string(rc));
    if ((selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY) && priv)
        rc = pqf_key_import_private(kem, priv->data, priv->data_size, &imported);
    else if ((selection & OSSL_KEYMGMT_SELECT_PUBLIC_KEY) && pub)
        rc = pqf_key_import_public(kem, pub->data, pub->data_size, &imported);
    else rc = PQF_ERR_KEY;
    pqf_kem_free(kem);
    /* A supplied public key must agree with the public key embedded in the secret. */
    if (!rc && priv && pub && pqf_key_has_private(imported)) {
        uint8_t *expected = malloc(key->info.public_key_bytes); size_t written = 0;
        if (!expected) rc = PQF_ERR_MEMORY;
        else {
            rc = pqf_key_export_public(imported, expected, key->info.public_key_bytes, &written);
            if (!rc && (pub->data_size != written || CRYPTO_memcmp(pub->data, expected, written)))
                rc = PQF_ERR_KEY;
            free(expected);
        }
    }
    if (rc) { pqf_key_free(imported); return fail(key->prov, "%s", pqf_error_string(rc)); }
    pqf_key_free(key->key); key->key = imported;
    return 1;
}
static int key_export(void *data, int selection, OSSL_CALLBACK *callback, void *user)
{
    KEY *key = data;
    if (!key || !callback || !key_has(key, selection) ||
        !(selection & OSSL_KEYMGMT_SELECT_KEYPAIR)) return 0;
    uint8_t *pub = NULL, *priv = NULL; size_t n = 0, count = 0;
    OSSL_PARAM params[3]; int rc = PQF_OK;
    if (selection & OSSL_KEYMGMT_SELECT_PUBLIC_KEY) {
        pub = malloc(key->info.public_key_bytes);
        rc = pub ? pqf_key_export_public(key->key, pub, key->info.public_key_bytes, &n) : PQF_ERR_MEMORY;
        if (!rc) params[count++] = OSSL_PARAM_construct_octet_string(OSSL_PKEY_PARAM_PUB_KEY, pub, n);
    }
    if (!rc && (selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY)) {
        priv = malloc(key->info.secret_key_bytes);
        rc = priv ? pqf_key_export_private(key->key, priv, key->info.secret_key_bytes, &n) : PQF_ERR_MEMORY;
        if (!rc) params[count++] = OSSL_PARAM_construct_octet_string(OSSL_PKEY_PARAM_PRIV_KEY, priv, n);
    }
    params[count] = OSSL_PARAM_construct_end();
    int success = !rc && callback(params, user);
    if (priv) { pqf_cleanse(priv, key->info.secret_key_bytes); free(priv); }
    free(pub);
    return success ? 1 : fail(key->prov, "key export failed");
}
static void *key_dup(const void *data, int selection)
{
    const KEY *original = data;
    if (!original || !key_has(original, selection)) return NULL;
    KEY *copy = key_new(original->prov, original->name);
    if (!copy) return NULL;
    copy->info = original->info; /* Preserve generation metadata across EVP copies. */
    if (!original->key) return copy;
    if (selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY) {
        pqf_key_up_ref(original->key); copy->key = original->key;
    } else if (selection & OSSL_KEYMGMT_SELECT_PUBLIC_KEY) {
        uint8_t *pub = malloc(original->info.public_key_bytes); size_t n = 0;
        PQF_KEM *kem = NULL;
        int rc = pub ? pqf_key_export_public(original->key, pub, original->info.public_key_bytes, &n) : PQF_ERR_MEMORY;
        if (!rc) rc = pqf_kem_fetch(original->prov->lib, original->name, "auto", &kem);
        if (!rc) rc = pqf_key_import_public(kem, pub, n, &copy->key);
        free(pub); pqf_kem_free(kem);
        if (rc) { key_free(copy); return NULL; }
    }
    return copy;
}
static int key_match(const void *first, const void *second, int selection)
{
    const KEY *a = first, *b = second;
    if (!a || !b || strcmp(a->name, b->name) || !key_has(a, selection) || !key_has(b, selection)) return 0;
    const int private_key = (selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY) != 0;
    if (!(selection & OSSL_KEYMGMT_SELECT_KEYPAIR)) return 1;
    size_t n = private_key ? a->info.secret_key_bytes : a->info.public_key_bytes, written;
    uint8_t *x = malloc(n), *y = malloc(n);
    int (*exporter)(const PQF_KEY *, uint8_t *, size_t, size_t *) =
        private_key ? pqf_key_export_private : pqf_key_export_public;
    int result = x && y && exporter(a->key, x, n, &written) == PQF_OK &&
        exporter(b->key, y, n, &written) == PQF_OK && !CRYPTO_memcmp(x, y, n);
    if (x) { pqf_cleanse(x, n); free(x); }
    if (y) { pqf_cleanse(y, n); free(y); }
    return result;
}
static const OSSL_PARAM key_gettable[] = {
    OSSL_PARAM_int(OSSL_PKEY_PARAM_BITS, NULL), OSSL_PARAM_int(OSSL_PKEY_PARAM_SECURITY_BITS, NULL),
    OSSL_PARAM_int(OSSL_PKEY_PARAM_MAX_SIZE, NULL),
    OSSL_PARAM_octet_string(OSSL_PKEY_PARAM_PUB_KEY, NULL, 0),
    OSSL_PARAM_octet_string(OSSL_PKEY_PARAM_PRIV_KEY, NULL, 0),
    OSSL_PARAM_octet_string(OSSL_PKEY_PARAM_ENCODED_PUBLIC_KEY, NULL, 0),
    OSSL_PARAM_utf8_string(PQF_PARAM_ALGORITHM, NULL, 0),
    OSSL_PARAM_size_t(PQF_PARAM_CIPHERTEXT_BYTES, NULL),
    OSSL_PARAM_size_t(PQF_PARAM_SECRET_BYTES, NULL),
    OSSL_PARAM_utf8_string(PQF_PARAM_ACTUAL_BACKEND, NULL, 0), OSSL_PARAM_END
};
static const OSSL_PARAM *key_gettable_params(void *provctx) { (void)provctx; return key_gettable; }
static int key_get_params(void *data, OSSL_PARAM params[])
{
    KEY *key = data;
    if (!key || !params) return 0;
    if (!set_int(params, OSSL_PKEY_PARAM_BITS, (int)key->info.target_security_bits) ||
        !set_int(params, OSSL_PKEY_PARAM_SECURITY_BITS, (int)key->info.target_security_bits) ||
        !set_int(params, OSSL_PKEY_PARAM_MAX_SIZE, (int)key->info.ciphertext_bytes) ||
        !set_string(params, PQF_PARAM_ALGORITHM, key->name) ||
        !set_string(params, PQF_PARAM_ACTUAL_BACKEND, key->info.backend) ||
        !set_size(params, PQF_PARAM_CIPHERTEXT_BYTES, key->info.ciphertext_bytes) ||
        !set_size(params, PQF_PARAM_SECRET_BYTES, key->info.shared_secret_bytes)) return 0;
    const char *names[] = {OSSL_PKEY_PARAM_PUB_KEY, OSSL_PKEY_PARAM_ENCODED_PUBLIC_KEY, OSSL_PKEY_PARAM_PRIV_KEY};
    for (unsigned i = 0; i < 3; ++i) {
        OSSL_PARAM *p = OSSL_PARAM_locate(params, names[i]);
        if (!p) continue;
        size_t n = i == 2 ? key->info.secret_key_bytes : key->info.public_key_bytes;
        if (p->data_type != OSSL_PARAM_OCTET_STRING || !key->key ||
            (i == 2 && !pqf_key_has_private(key->key))) return 0;
        p->return_size = n;
        if (!p->data) continue;
        size_t written;
        if ((i == 2 ? pqf_key_export_private(key->key, p->data, p->data_size, &written) :
                      pqf_key_export_public(key->key, p->data, p->data_size, &written)) != PQF_OK)
            return fail(key->prov, "key output buffer has the wrong type or capacity");
    }
    return 1;
}
static const OSSL_PARAM backend_settable[] = {
    OSSL_PARAM_utf8_string(PQF_PARAM_BACKEND, NULL, 0), OSSL_PARAM_END
};
static const OSSL_PARAM *gen_settable(void *genctx, void *provctx)
{ (void)genctx; (void)provctx; return backend_settable; }
static int gen_set_params(void *data, const OSSL_PARAM params[])
{
    GENERATOR *g = data; char backend[16]; PQF_KEM *kem = NULL;
    memcpy(backend, g->backend, sizeof(backend));
    if (!backend_params(g->prov, params, backend)) return 0;
    int rc = pqf_kem_fetch(g->prov->lib, g->name, backend, &kem);
    pqf_kem_free(kem);
    if (rc) return fail(g->prov, "%s: backend=%s", pqf_error_string(rc), backend);
    memcpy(g->backend, backend, sizeof(backend)); return 1;
}
static void *gen_init(PROVIDER *p, const char *name, int selection, const OSSL_PARAM params[])
{
    if (!(selection & OSSL_KEYMGMT_SELECT_KEYPAIR)) return NULL;
    GENERATOR *g = calloc(1, sizeof(*g));
    if (!g) return NULL;
    g->prov = p; g->name = name; g->selection = selection; strcpy(g->backend, "auto");
    if (!gen_set_params(g, params)) { free(g); return NULL; }
    return g;
}
static void *gen_key(void *data, OSSL_CALLBACK *callback, void *user)
{
    (void)callback; (void)user;
    GENERATOR *g = data; KEY *key = key_new(g->prov, g->name); PQF_KEM *kem = NULL;
    if (!key) return NULL;
    int rc = pqf_kem_fetch(g->prov->lib, g->name, g->backend, &kem);
    if (!rc) rc = pqf_key_generate(kem, &key->key);
    if (!rc) pqf_kem_info(kem, &key->info);
    pqf_kem_free(kem);
    if (rc) { key_free(key); fail(g->prov, "%s", pqf_error_string(rc)); return NULL; }
    if (!(g->selection & OSSL_KEYMGMT_SELECT_PRIVATE_KEY)) {
        KEY *pub = key_dup(key, OSSL_KEYMGMT_SELECT_PUBLIC_KEY); key_free(key); return pub;
    }
    return key;
}
static void gen_cleanup(void *data) { free(data); }

static int op_bind(OPERATION *o, PQF_KEY *key, const char *backend, int mode)
{
    PQF_IMPL_INFO identity, actual; PQF_KEM *kem = NULL; PQF_OPCTX *op = NULL;
    if (!key || (mode == 2 && !pqf_key_has_private(key))) return fail(o->prov, "private key required");
    int rc = pqf_key_info(key, &identity);
    if (!rc) rc = pqf_kem_fetch(o->prov->lib, identity.name, backend, &kem);
    if (!rc) rc = pqf_opctx_new(kem, key, &op);
    if (rc) { pqf_kem_free(kem); return fail(o->prov, "%s: backend=%s", pqf_error_string(rc), backend); }
    pqf_kem_info(kem, &actual); pqf_key_up_ref(key);
    pqf_opctx_free(o->op); pqf_kem_free(o->kem); pqf_key_free(o->key);
    o->key = key; o->kem = kem; o->op = op; o->mode = mode; o->info = actual;
    /* backend can point into o->backend in duplication paths. */
    memmove(o->backend, backend, strlen(backend)+1); return 1;
}
static void *op_new(void *provctx)
{
    OPERATION *o = calloc(1, sizeof(*o));
    if (o) { o->prov = provctx; strcpy(o->backend, "auto"); }
    return o;
}
static void op_free(void *data)
{
    OPERATION *o = data;
    if (o) { pqf_opctx_free(o->op); pqf_kem_free(o->kem); pqf_key_free(o->key); free(o); }
}
static int op_init(void *data, void *keydata, const OSSL_PARAM params[], int mode)
{
    OPERATION *o = data; KEY *key = keydata;
    if (!o || !key || key->prov != o->prov) return 0;
    if (params && OSSL_PARAM_locate_const(params, OSSL_KEM_PARAM_OPERATION))
        return fail(o->prov, "this KEM has no selectable operation mode");
    char backend[16]; memcpy(backend, o->backend, sizeof(backend));
    return backend_params(o->prov, params, backend) && op_bind(o, key->key, backend, mode);
}
static int enc_init(void *o, void *key, const OSSL_PARAM params[]) { return op_init(o, key, params, 1); }
static int dec_init(void *o, void *key, const OSSL_PARAM params[]) { return op_init(o, key, params, 2); }
static int op_set_params(void *data, const OSSL_PARAM params[])
{
    OPERATION *o = data; char backend[16]; memcpy(backend, o->backend, sizeof(backend));
    if (params && OSSL_PARAM_locate_const(params, OSSL_KEM_PARAM_OPERATION))
        return fail(o->prov, "this KEM has no selectable operation mode");
    if (!backend_params(o->prov, params, backend)) return 0;
    if (o->key) return op_bind(o, o->key, backend, o->mode);
    memcpy(o->backend, backend, sizeof(backend)); return 1;
}
static void *op_dup(void *data)
{
    OPERATION *original = data, *copy = op_new(original->prov);
    if (!copy) return NULL;
    memcpy(copy->backend, original->backend, sizeof(copy->backend));
    if (original->key && !op_bind(copy, original->key, copy->backend, original->mode)) {
        op_free(copy); return NULL;
    }
    return copy;
}
static const OSSL_PARAM op_gettable[] = {
    OSSL_PARAM_utf8_string(PQF_PARAM_BACKEND, NULL, 0),
    OSSL_PARAM_utf8_string(PQF_PARAM_ACTUAL_BACKEND, NULL, 0),
    OSSL_PARAM_utf8_string(PQF_PARAM_ALGORITHM, NULL, 0),
    OSSL_PARAM_utf8_string(PQF_PARAM_SOURCE_COMMIT, NULL, 0),
    OSSL_PARAM_size_t(PQF_PARAM_CIPHERTEXT_BYTES, NULL),
    OSSL_PARAM_size_t(PQF_PARAM_SECRET_BYTES, NULL), OSSL_PARAM_END
};
static const OSSL_PARAM *op_gettable_params(void *op, void *prov)
{ (void)op; (void)prov; return op_gettable; }
static int op_get_params(void *data, OSSL_PARAM params[])
{
    OPERATION *o = data;
    if (!o || !params) return 0;
    return set_string(params, PQF_PARAM_BACKEND, o->backend) &&
        set_string(params, PQF_PARAM_ACTUAL_BACKEND, o->op ? o->info.backend : "unresolved") &&
        set_string(params, PQF_PARAM_ALGORITHM, o->op ? o->info.name : "") &&
        set_string(params, PQF_PARAM_SOURCE_COMMIT, o->op ? o->info.source_commit : "") &&
        set_size(params, PQF_PARAM_CIPHERTEXT_BYTES, o->info.ciphertext_bytes) &&
        set_size(params, PQF_PARAM_SECRET_BYTES, o->info.shared_secret_bytes);
}
static int enc(void *data, unsigned char *out, size_t *outlen, unsigned char *ss, size_t *sslen)
{
    OPERATION *o = data;
    if (!o || !o->op || o->mode != 1 || !outlen || !sslen) return 0;
    size_t ct_cap = out ? *outlen : 0, ss_cap = out ? *sslen : 0;
    *outlen = o->info.ciphertext_bytes; *sslen = o->info.shared_secret_bytes;
    if (!out) return 1;
    if (!ss || ct_cap < *outlen || ss_cap < *sslen) return fail(o->prov, "encapsulation buffer too small");
    int rc = pqf_kem_encapsulate(o->op, out, ct_cap, ss, ss_cap);
    return !rc || fail(o->prov, "%s", pqf_error_string(rc));
}
static int dec(void *data, unsigned char *out, size_t *outlen, const unsigned char *in, size_t inlen)
{
    OPERATION *o = data;
    if (!o || !o->op || o->mode != 2 || !outlen) return 0;
    size_t cap = out ? *outlen : 0; *outlen = o->info.shared_secret_bytes;
    if (!out) return 1;
    if (cap < *outlen) return fail(o->prov, "decapsulation buffer too small");
    int rc = pqf_kem_decapsulate(o->op, in, inlen, out, cap);
    return !rc || fail(o->prov, "%s", pqf_error_string(rc));
}
#define DISPATCH(id, fn) {id, (void (*)(void))fn}
static const OSSL_DISPATCH kem_dispatch[] = {
    DISPATCH(OSSL_FUNC_KEM_NEWCTX, op_new), DISPATCH(OSSL_FUNC_KEM_FREECTX, op_free),
    DISPATCH(OSSL_FUNC_KEM_DUPCTX, op_dup),
    DISPATCH(OSSL_FUNC_KEM_ENCAPSULATE_INIT, enc_init), DISPATCH(OSSL_FUNC_KEM_ENCAPSULATE, enc),
    DISPATCH(OSSL_FUNC_KEM_DECAPSULATE_INIT, dec_init), DISPATCH(OSSL_FUNC_KEM_DECAPSULATE, dec),
    DISPATCH(OSSL_FUNC_KEM_SET_CTX_PARAMS, op_set_params),
    DISPATCH(OSSL_FUNC_KEM_SETTABLE_CTX_PARAMS, gen_settable),
    DISPATCH(OSSL_FUNC_KEM_GET_CTX_PARAMS, op_get_params),
    DISPATCH(OSSL_FUNC_KEM_GETTABLE_CTX_PARAMS, op_gettable_params), {0, NULL}
};
#define PQF_PROVIDER_ALGORITHM(id, name) \
    static void *new_##id(void *p) { return key_new(p, name); } \
    static void *gen_init_##id(void *p, int selection, const OSSL_PARAM params[]) \
    { return gen_init(p, name, selection, params); } \
    static const OSSL_DISPATCH key_dispatch_##id[] = { \
        DISPATCH(OSSL_FUNC_KEYMGMT_NEW, new_##id), DISPATCH(OSSL_FUNC_KEYMGMT_FREE, key_free), \
        DISPATCH(OSSL_FUNC_KEYMGMT_HAS, key_has), DISPATCH(OSSL_FUNC_KEYMGMT_VALIDATE, key_validate), \
        DISPATCH(OSSL_FUNC_KEYMGMT_MATCH, key_match), DISPATCH(OSSL_FUNC_KEYMGMT_DUP, key_dup), \
        DISPATCH(OSSL_FUNC_KEYMGMT_IMPORT, key_import), DISPATCH(OSSL_FUNC_KEYMGMT_IMPORT_TYPES, key_import_types), \
        DISPATCH(OSSL_FUNC_KEYMGMT_EXPORT, key_export), DISPATCH(OSSL_FUNC_KEYMGMT_EXPORT_TYPES, key_import_types), \
        DISPATCH(OSSL_FUNC_KEYMGMT_GET_PARAMS, key_get_params), \
        DISPATCH(OSSL_FUNC_KEYMGMT_GETTABLE_PARAMS, key_gettable_params), \
        DISPATCH(OSSL_FUNC_KEYMGMT_GEN_INIT, gen_init_##id), \
        DISPATCH(OSSL_FUNC_KEYMGMT_GEN_SET_PARAMS, gen_set_params), \
        DISPATCH(OSSL_FUNC_KEYMGMT_GEN_SETTABLE_PARAMS, gen_settable), \
        DISPATCH(OSSL_FUNC_KEYMGMT_GEN, gen_key), DISPATCH(OSSL_FUNC_KEYMGMT_GEN_CLEANUP, gen_cleanup), {0, NULL} \
    };
#include "provider_algorithms.h"
#undef PQF_PROVIDER_ALGORITHM
static const OSSL_ALGORITHM key_algorithms[] = {
#define PQF_PROVIDER_ALGORITHM(id, name) {name, "provider=pqforge", key_dispatch_##id, "PQForge experimental KEM"},
#include "provider_algorithms.h"
#undef PQF_PROVIDER_ALGORITHM
    {NULL, NULL, NULL, NULL}
};
static const OSSL_ALGORITHM kem_algorithms[] = {
#define PQF_PROVIDER_ALGORITHM(id, name) {name, "provider=pqforge", kem_dispatch, "PQForge experimental KEM"},
#include "provider_algorithms.h"
#undef PQF_PROVIDER_ALGORITHM
    {NULL, NULL, NULL, NULL}
};
static const OSSL_ALGORITHM *query(void *data, int operation, int *no_cache)
{
    (void)data; *no_cache = 0;
    if (operation == OSSL_OP_KEYMGMT) return key_algorithms;
    if (operation == OSSL_OP_KEM) return kem_algorithms;
    return NULL;
}
static const OSSL_PARAM provider_gettable[] = {
    OSSL_PARAM_utf8_ptr(OSSL_PROV_PARAM_NAME, NULL, 0),
    OSSL_PARAM_utf8_ptr(OSSL_PROV_PARAM_VERSION, NULL, 0),
    OSSL_PARAM_utf8_ptr(OSSL_PROV_PARAM_BUILDINFO, NULL, 0),
    OSSL_PARAM_int(OSSL_PROV_PARAM_STATUS, NULL), OSSL_PARAM_END
};
static const OSSL_PARAM *provider_gettable_params(void *data) { (void)data; return provider_gettable; }
static int provider_get_params(void *data, OSSL_PARAM params[])
{
    (void)data; OSSL_PARAM *p;
    p = OSSL_PARAM_locate(params, OSSL_PROV_PARAM_NAME);
    if (p && !OSSL_PARAM_set_utf8_ptr(p, "PQForge")) return 0;
    p = OSSL_PARAM_locate(params, OSSL_PROV_PARAM_VERSION);
    if (p && !OSSL_PARAM_set_utf8_ptr(p, pqf_version())) return 0;
    p = OSSL_PARAM_locate(params, OSSL_PROV_PARAM_BUILDINFO);
    if (p && !OSSL_PARAM_set_utf8_ptr(p, "KEYMGMT/KEM adapter; external pinned algorithms")) return 0;
    return set_int(params, OSSL_PROV_PARAM_STATUS, 1);
}
static const OSSL_ITEM reasons[] = {{1, "PQForge operation failed"}, {0, NULL}};
static const OSSL_ITEM *reason_strings(void *data) { (void)data; return reasons; }
static void teardown(void *data)
{
    PROVIDER *p = data;
    if (p) { pqf_libctx_free(p->lib); OSSL_LIB_CTX_free(p->child); free(p); }
}
static const OSSL_DISPATCH provider_dispatch[] = {
    DISPATCH(OSSL_FUNC_PROVIDER_TEARDOWN, teardown),
    DISPATCH(OSSL_FUNC_PROVIDER_GETTABLE_PARAMS, provider_gettable_params),
    DISPATCH(OSSL_FUNC_PROVIDER_GET_PARAMS, provider_get_params),
    DISPATCH(OSSL_FUNC_PROVIDER_QUERY_OPERATION, query),
    DISPATCH(OSSL_FUNC_PROVIDER_GET_REASON_STRINGS, reason_strings), {0, NULL}
};
PQF_API int OSSL_provider_init(const OSSL_CORE_HANDLE *handle, const OSSL_DISPATCH *in,
                               const OSSL_DISPATCH **out, void **provctx)
{
    PROVIDER *p = calloc(1, sizeof(*p));
    if (!p) return 0;
    p->handle = handle;
    for (const OSSL_DISPATCH *d = in; d->function_id; ++d) {
        if (d->function_id == OSSL_FUNC_CORE_NEW_ERROR) p->new_error = OSSL_FUNC_core_new_error(d);
        if (d->function_id == OSSL_FUNC_CORE_VSET_ERROR) p->set_error = OSSL_FUNC_core_vset_error(d);
    }
    p->child = OSSL_LIB_CTX_new_child(handle, in);
    PQF_CONFIG config = {random_host, p};
    if (p->child) p->lib = pqf_libctx_new(&config);
    if (!p->lib) { teardown(p); return 0; }
    *provctx = p; *out = provider_dispatch; return 1;
}
