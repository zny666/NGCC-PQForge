#ifndef PQFORGE_CRYPTO_H
#define PQFORGE_CRYPTO_H

#include <stddef.h>
#include <stdint.h>

#if defined(_WIN32)
#define PQF_API __declspec(dllexport)
#else
#define PQF_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

typedef struct pqf_libctx PQF_LIBCTX;
typedef struct pqf_kem PQF_KEM;
typedef struct pqf_key PQF_KEY;
typedef struct pqf_opctx PQF_OPCTX;

enum {
    PQF_OK = 0, PQF_ERR_ARGUMENT = -1, PQF_ERR_MEMORY = -2,
    PQF_ERR_UNAVAILABLE = -3, PQF_ERR_BUFFER = -4, PQF_ERR_RANDOM = -5,
    PQF_ERR_KEY = -6, PQF_ERR_ALGORITHM = -7, PQF_ERR_INTERNAL = -8
};

/* Return zero on success. A custom RNG is explicit and owned by the caller. */
typedef int (*PQF_RANDOM_FN)(void *user, uint8_t *out, size_t len);
typedef struct { PQF_RANDOM_FN random; void *random_user; } PQF_CONFIG;
typedef struct {
    const char *name;
    const char *backend;
    const char *source_commit;
    unsigned target_security_bits;
    size_t public_key_bytes, secret_key_bytes, ciphertext_bytes, shared_secret_bytes;
    int compiled, available;
} PQF_IMPL_INFO;

PQF_API const char *pqf_version(void);
PQF_API const char *pqf_error_string(int error);
/* Clear exported secret buffers without allowing dead-store elimination. */
PQF_API void pqf_cleanse(void *data, size_t len);
PQF_API PQF_LIBCTX *pqf_libctx_new(const PQF_CONFIG *config);
PQF_API void pqf_libctx_free(PQF_LIBCTX *ctx);
PQF_API size_t pqf_impl_count(void);
PQF_API int pqf_impl_info(size_t index, PQF_IMPL_INFO *info);
/* backend: auto, scalar, neon, avx2, or rvv; explicit requests never fall back. */
PQF_API int pqf_kem_fetch(PQF_LIBCTX *ctx, const char *name,
                          const char *backend, PQF_KEM **out);
PQF_API int pqf_kem_info(const PQF_KEM *kem, PQF_IMPL_INFO *info);
PQF_API void pqf_kem_free(PQF_KEM *kem);
PQF_API int pqf_key_generate(PQF_KEM *kem, PQF_KEY **out);
PQF_API int pqf_key_import_public(PQF_KEM *kem, const uint8_t *data,
                                  size_t len, PQF_KEY **out);
PQF_API int pqf_key_import_private(PQF_KEM *kem, const uint8_t *data,
                                   size_t len, PQF_KEY **out);
/* out=NULL, capacity=0 queries size; returned bytes are upstream raw format. */
PQF_API int pqf_key_export_public(const PQF_KEY *key, uint8_t *out,
                                  size_t capacity, size_t *written);
PQF_API int pqf_key_export_private(const PQF_KEY *key, uint8_t *out,
                                   size_t capacity, size_t *written);
PQF_API void pqf_key_free(PQF_KEY *key);
/* Retain an immutable key; identity and private-key presence are queryable. */
PQF_API int pqf_key_up_ref(PQF_KEY *key);
PQF_API int pqf_key_info(const PQF_KEY *key, PQF_IMPL_INFO *info);
PQF_API int pqf_key_has_private(const PQF_KEY *key);
/* An operation retains its algorithm, library context, and immutable key. */
PQF_API int pqf_opctx_new(PQF_KEM *kem, PQF_KEY *key, PQF_OPCTX **out);
PQF_API void pqf_opctx_free(PQF_OPCTX *op);
PQF_API int pqf_kem_encapsulate(PQF_OPCTX *op, uint8_t *ct, size_t ct_capacity,
                                uint8_t *secret, size_t secret_capacity);
/* Invalid ciphertext contents use implicit rejection and still return PQF_OK. */
PQF_API int pqf_kem_decapsulate(PQF_OPCTX *op, const uint8_t *ct, size_t ct_len,
                                uint8_t *secret, size_t secret_capacity);

#ifdef __cplusplus
}
#endif
#endif
