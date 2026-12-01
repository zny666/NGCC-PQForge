#include <pqforge/crypto.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv)
{
    const char *name = argc > 1 ? argv[1] : "scloudplus-ngcc2026-128-aes";
    const char *backend = argc > 2 ? argv[2] : "auto";
    PQF_LIBCTX *lib = pqf_libctx_new(NULL);
    PQF_KEM *kem = NULL; PQF_KEY *key = NULL; PQF_OPCTX *op = NULL;
    PQF_IMPL_INFO info = {0};
    uint8_t *ct = NULL, *sent = NULL, *received = NULL;
    int rc = lib ? pqf_kem_fetch(lib, name, backend, &kem) : PQF_ERR_MEMORY;
    if (rc) goto done;
    rc = pqf_kem_info(kem, &info);
    if (rc) goto done;
    ct = malloc(info.ciphertext_bytes);
    sent = malloc(info.shared_secret_bytes); received = malloc(info.shared_secret_bytes);
    if (!ct || !sent || !received) { rc = PQF_ERR_MEMORY; goto done; }
    rc = pqf_key_generate(kem, &key);
    if (!rc) rc = pqf_opctx_new(kem, key, &op);
    if (!rc) rc = pqf_kem_encapsulate(op, ct, info.ciphertext_bytes, sent, info.shared_secret_bytes);
    if (!rc) rc = pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, received, info.shared_secret_bytes);
    if (!rc && memcmp(sent, received, info.shared_secret_bytes)) rc = PQF_ERR_KEY;
    if (!rc) printf("PASS %s backend=%s shared_secret_bytes=%zu\n",
                    info.name, info.backend, info.shared_secret_bytes);
done:
    if (sent) { pqf_cleanse(sent, info.shared_secret_bytes); free(sent); }
    if (received) { pqf_cleanse(received, info.shared_secret_bytes); free(received); }
    free(ct); pqf_opctx_free(op); pqf_key_free(key); pqf_kem_free(kem); pqf_libctx_free(lib);
    if (rc) fprintf(stderr, "%s\n", pqf_error_string(rc));
    return rc ? 1 : 0;
}
