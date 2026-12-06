#include "internal.h"
#include <openssl/crypto.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int pqf_selftest(const char *name, const char *backend, unsigned rounds)
{
    PQF_LIBCTX *lib = pqf_libctx_new(NULL);
    PQF_KEM *kem = NULL;
    PQF_IMPL_INFO info;
    int result = pqf_kem_fetch(lib, name, backend, &kem);
    if (result) { pqf_libctx_free(lib); return result; }
    pqf_kem_info(kem, &info);
    uint8_t *ct = malloc(info.ciphertext_bytes);
    uint8_t *ss = malloc(info.shared_secret_bytes);
    uint8_t *received = malloc(info.shared_secret_bytes);
    uint8_t *again = malloc(info.shared_secret_bytes);
    if (!ct || !ss || !received || !again) { result = PQF_ERR_MEMORY; goto done; }
    for (unsigned i = 0; i < rounds; ++i) {
        PQF_KEY *key = NULL; PQF_OPCTX *op = NULL;
        result = pqf_key_generate(kem, &key);
        if (!result) result = pqf_opctx_new(kem, key, &op);
        if (!result) result = pqf_kem_encapsulate(op, ct, info.ciphertext_bytes, ss, info.shared_secret_bytes);
        if (!result) result = pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, received, info.shared_secret_bytes);
        if (!result && CRYPTO_memcmp(ss, received, info.shared_secret_bytes)) result = PQF_ERR_KEY;
        if (!result) {
            ct[0] ^= 1;
            result = pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, received, info.shared_secret_bytes);
            if (!result) result = pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, again, info.shared_secret_bytes);
            if (!result && (!CRYPTO_memcmp(ss, received, info.shared_secret_bytes) ||
                            CRYPTO_memcmp(received, again, info.shared_secret_bytes))) result = PQF_ERR_KEY;
        }
        pqf_opctx_free(op); pqf_key_free(key);
        if (result) break;
    }
done:
    if (ss) { pqf_cleanse(ss, info.shared_secret_bytes); free(ss); }
    if (received) { pqf_cleanse(received, info.shared_secret_bytes); free(received); }
    if (again) { pqf_cleanse(again, info.shared_secret_bytes); free(again); }
    free(ct); pqf_kem_free(kem); pqf_libctx_free(lib);
    return result;
}
