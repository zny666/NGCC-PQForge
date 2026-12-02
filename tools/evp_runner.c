#include "runner.h"
#include <pqforge/provider.h>
#include <openssl/crypto.h>
#include <openssl/err.h>
#include <openssl/evp.h>
#include <openssl/params.h>
#include <openssl/provider.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int pqf_evp_run(const char *name, const char *backend, unsigned samples, const char *environment,
                 const char *provider_path, int benchmark)
{
    int result = 1;
    PQF_LIBCTX *native = pqf_libctx_new(NULL); PQF_KEM *kem = NULL; PQF_IMPL_INFO info = {0};
    OSSL_LIB_CTX *ssl = OSSL_LIB_CTX_new();
    OSSL_PROVIDER *defaults = NULL, *provider = NULL;
    EVP_PKEY_CTX *generator = NULL, *enc = NULL, *dec = NULL; EVP_PKEY *key = NULL;
    uint8_t *ct = NULL, *ss = NULL, *recovered = NULL, *rejected = NULL;
    double *times = NULL, *cpu_times = NULL;
    int rc = pqf_kem_fetch(native, name, backend, &kem);
    if (rc) { fprintf(stderr, "%s\n", pqf_error_string(rc)); goto done; }
    pqf_kem_info(kem, &info);
    if (!ssl || (provider_path && !OSSL_PROVIDER_set_default_search_path(ssl, provider_path))) goto done;
    defaults = OSSL_PROVIDER_load(ssl, "default"); provider = OSSL_PROVIDER_load(ssl, "pqforge");
    if (!defaults || !provider) goto done;
    generator = EVP_PKEY_CTX_new_from_name(ssl, name, "provider=pqforge");
    OSSL_PARAM params[] = {
        OSSL_PARAM_construct_utf8_string(PQF_PARAM_BACKEND, (char *)backend, 0), OSSL_PARAM_construct_end()
    };
    if (!generator || EVP_PKEY_keygen_init(generator) != 1 || EVP_PKEY_CTX_set_params(generator, params) != 1)
        goto done;
    ct = malloc(info.ciphertext_bytes); ss = malloc(info.shared_secret_bytes);
    recovered = malloc(info.shared_secret_bytes); rejected = malloc(info.shared_secret_bytes);
    times = calloc((size_t)samples*3, sizeof(*times));
    if (pqf_collect_cpu_time) cpu_times = calloc((size_t)samples*3, sizeof(*cpu_times));
    if (!ct || !ss || !recovered || !rejected || !times || (pqf_collect_cpu_time && !cpu_times)) goto done;
    for (unsigned i = 0; i <= samples; ++i) {
        size_t ctlen = info.ciphertext_bytes, sslen = info.shared_secret_bytes, received_len = sslen;
        double key_time = 0, enc_time = 0, key_cpu = 0, enc_cpu = 0;
        double cpu_start = 0, start = 0;
        if (pqf_fixed_decaps_input && i) goto decapsulation;
        cpu_start = pqf_collect_cpu_time ? pqf_cpu_now_ns() : 0;
        start = pqf_now_ns();
        if (EVP_PKEY_generate(generator, &key) != 1) goto done;
        key_time = pqf_now_ns()-start;
        if (cpu_times) key_cpu = pqf_cpu_now_ns()-cpu_start;
        enc = EVP_PKEY_CTX_new_from_pkey(ssl, key, "provider=pqforge");
        dec = EVP_PKEY_CTX_new_from_pkey(ssl, key, "provider=pqforge");
        if (!enc || !dec || EVP_PKEY_encapsulate_init(enc, params) != 1 ||
            EVP_PKEY_decapsulate_init(dec, params) != 1) goto done;
        char actual[16];
        OSSL_PARAM query[] = {
            OSSL_PARAM_construct_utf8_string(PQF_PARAM_ACTUAL_BACKEND, actual, sizeof(actual)),
            OSSL_PARAM_construct_end()
        };
        if (EVP_PKEY_CTX_get_params(enc, query) != 1 || strcmp(actual, info.backend) ||
            EVP_PKEY_CTX_get_params(dec, query) != 1 || strcmp(actual, info.backend)) goto done;
        cpu_start = pqf_collect_cpu_time ? pqf_cpu_now_ns() : 0; start = pqf_now_ns();
        if (EVP_PKEY_encapsulate(enc, ct, &ctlen, ss, &sslen) != 1) goto done;
        enc_time = pqf_now_ns()-start;
        if (cpu_times) enc_cpu = pqf_cpu_now_ns()-cpu_start;
decapsulation:
        cpu_start = pqf_collect_cpu_time ? pqf_cpu_now_ns() : 0; start = pqf_now_ns();
        if (EVP_PKEY_decapsulate(dec, recovered, &received_len, ct, ctlen) != 1) goto done;
        double dec_time = pqf_now_ns()-start;
        double dec_cpu = cpu_times ? pqf_cpu_now_ns()-cpu_start : 0;
        if (ctlen != info.ciphertext_bytes || sslen != info.shared_secret_bytes ||
            received_len != sslen || CRYPTO_memcmp(ss, recovered, sslen)) goto done;
        if (!i) {
            ct[0] ^= 1; received_len = sslen;
            if (EVP_PKEY_decapsulate(dec, recovered, &received_len, ct, ctlen) != 1) goto done;
            received_len = sslen;
            if (EVP_PKEY_decapsulate(dec, rejected, &received_len, ct, ctlen) != 1 ||
                !CRYPTO_memcmp(ss, recovered, sslen) || CRYPTO_memcmp(rejected, recovered, sslen)) goto done;
            ct[0] ^= 1;
        } else {
            times[3*(i-1)] = key_time; times[3*(i-1)+1] = enc_time; times[3*(i-1)+2] = dec_time;
            if (cpu_times) {
                cpu_times[3*(i-1)] = key_cpu; cpu_times[3*(i-1)+1] = enc_cpu; cpu_times[3*(i-1)+2] = dec_cpu;
            }
        }
        if (!pqf_fixed_decaps_input) {
            EVP_PKEY_CTX_free(enc); enc = NULL; EVP_PKEY_CTX_free(dec); dec = NULL;
            EVP_PKEY_free(key); key = NULL;
        }
    }
    if (benchmark) pqf_print_measurements(&info, backend, samples, environment,
                                         pqf_fixed_decaps_input ? "evp-fixed-input-decaps" : "evp-api",
                                         "OpenSSL host RAND_bytes_ex", times, cpu_times);
    else printf("PASS %s requested_backend=%s actual_backend=%s api=evp\n", name, backend, info.backend);
    result = 0;
done:
    if (result) { fprintf(stderr, "EVP operation failed\n"); ERR_print_errors_fp(stderr); }
    EVP_PKEY_CTX_free(enc); EVP_PKEY_CTX_free(dec); EVP_PKEY_free(key); EVP_PKEY_CTX_free(generator);
    OSSL_PROVIDER_unload(provider); OSSL_PROVIDER_unload(defaults); OSSL_LIB_CTX_free(ssl);
    pqf_kem_free(kem); pqf_libctx_free(native);
    free(ct); free(times); free(cpu_times);
    if (ss) { pqf_cleanse(ss, info.shared_secret_bytes); free(ss); }
    if (recovered) { pqf_cleanse(recovered, info.shared_secret_bytes); free(recovered); }
    if (rejected) { pqf_cleanse(rejected, info.shared_secret_bytes); free(rejected); }
    return result;
}
