/* This application links only OpenSSL; PQForge is loaded as a Provider. */
#include <pqforge/provider.h>
#include <openssl/crypto.h>
#include <openssl/err.h>
#include <openssl/evp.h>
#include <openssl/params.h>
#include <openssl/provider.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv)
{
    const char *directory = argc > 1 ? argv[1] : NULL;
    const char *name = argc > 2 ? argv[2] : "scloudplus-ngcc2026-128-aes";
    const char *backend = argc > 3 ? argv[3] : "auto";
    OSSL_LIB_CTX *lib = OSSL_LIB_CTX_new();
    OSSL_PROVIDER *defaults = NULL, *provider = NULL;
    EVP_PKEY_CTX *generator = NULL, *enc = NULL, *dec = NULL;
    EVP_PKEY *key = NULL; unsigned char *ct = NULL, *ss = NULL, *recovered = NULL;
    size_t ctlen = 0, sslen = 0; int result = 1;
    if (!lib || (directory && !OSSL_PROVIDER_set_default_search_path(lib, directory))) goto done;
    defaults = OSSL_PROVIDER_load(lib, "default"); provider = OSSL_PROVIDER_load(lib, "pqforge");
    if (!defaults || !provider) goto done;
    OSSL_PARAM params[] = {
        OSSL_PARAM_construct_utf8_string(PQF_PARAM_BACKEND, (char *)backend, 0), OSSL_PARAM_construct_end()
    };
    generator = EVP_PKEY_CTX_new_from_name(lib, name, "provider=pqforge");
    if (!generator || EVP_PKEY_keygen_init(generator) != 1 ||
        EVP_PKEY_CTX_set_params(generator, params) != 1 || EVP_PKEY_generate(generator, &key) != 1) goto done;
    enc = EVP_PKEY_CTX_new_from_pkey(lib, key, "provider=pqforge");
    dec = EVP_PKEY_CTX_new_from_pkey(lib, key, "provider=pqforge");
    if (!enc || !dec || EVP_PKEY_encapsulate_init(enc, params) != 1 ||
        EVP_PKEY_decapsulate_init(dec, params) != 1 ||
        EVP_PKEY_encapsulate(enc, NULL, &ctlen, NULL, &sslen) != 1) goto done;
    ct = malloc(ctlen); ss = malloc(sslen); recovered = malloc(sslen);
    if (!ct || !ss || !recovered) goto done;
    size_t received_len = sslen;
    if (EVP_PKEY_encapsulate(enc, ct, &ctlen, ss, &sslen) != 1 ||
        EVP_PKEY_decapsulate(dec, recovered, &received_len, ct, ctlen) != 1 ||
        received_len != sslen || CRYPTO_memcmp(ss, recovered, sslen)) goto done;
    char actual[16];
    OSSL_PARAM query[] = {
        OSSL_PARAM_construct_utf8_string(PQF_PARAM_ACTUAL_BACKEND, actual, sizeof(actual)),
        OSSL_PARAM_construct_end()
    };
    if (EVP_PKEY_CTX_get_params(enc, query) != 1) goto done;
    printf("PASS EVP %s requested_backend=%s actual_backend=%s shared_secret_bytes=%zu\n",
           name, backend, actual, sslen); result = 0;
done:
    if (result) ERR_print_errors_fp(stderr);
    if (ss) { OPENSSL_cleanse(ss, sslen); free(ss); }
    if (recovered) { OPENSSL_cleanse(recovered, sslen); free(recovered); }
    free(ct); EVP_PKEY_CTX_free(enc); EVP_PKEY_CTX_free(dec);
    EVP_PKEY_free(key); EVP_PKEY_CTX_free(generator);
    OSSL_PROVIDER_unload(provider); OSSL_PROVIDER_unload(defaults); OSSL_LIB_CTX_free(lib);
    return result;
}
