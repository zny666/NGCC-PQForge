#ifndef PQFORGE_NGCC_H
#define PQFORGE_NGCC_H
#include <pqforge/crypto.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct pqf_ngcc PQF_NGCC;
enum { PQF_NGCC_KEM = 1, PQF_NGCC_SIGNATURE = 2, PQF_NGCC_KEX = 3, PQF_NGCC_HASH = 4 };
typedef struct {
    unsigned type;
    const char *id, *algorithm, *instance, *variant;
    size_t pk_bytes, sk_bytes, ct_bytes, ss_bytes, signature_bytes;
    size_t state_a_bytes, state_b_bytes, message_bytes, digest_bytes;
    unsigned passes, digest_bits;
} PQF_NGCC_INFO;
/* KEX pk/sk sizes are maxima: initiator and responder may return different
 * actual lengths, including zero for a party without a long-term key. */
/* length is input length for inputs/state, and actual length on successful output.
 * Output buffers must not overlap inputs or each other. */
typedef struct { uint8_t *data; size_t capacity, length; } PQF_BUFFER;

/* Load a trusted, locally built reference module. Each handle owns its DRNG state.
 * A NULL config uses the system RNG. References remain serialized because
 * submitted implementations can contain additional mutable globals. */
PQF_API int pqf_ngcc_open(const char *module_path, const PQF_CONFIG *config, PQF_NGCC **out);
PQF_API void pqf_ngcc_close(PQF_NGCC *ctx);
PQF_API int pqf_ngcc_info(const PQF_NGCC *ctx, PQF_NGCC_INFO *info);
/* Explicit deterministic seed for reproducing upstream KATs. */
PQF_API int pqf_ngcc_seed(PQF_NGCC *ctx, const uint8_t *seed, size_t len);
PQF_API int pqf_ngcc_keygen(PQF_NGCC *ctx, PQF_BUFFER *pk, PQF_BUFFER *sk);
PQF_API int pqf_ngcc_encaps(PQF_NGCC *ctx, const PQF_BUFFER *pk, PQF_BUFFER *ct, PQF_BUFFER *ss);
PQF_API int pqf_ngcc_decaps(PQF_NGCC *ctx, const PQF_BUFFER *sk, const PQF_BUFFER *ct, PQF_BUFFER *ss);
PQF_API int pqf_ngcc_sign(PQF_NGCC *ctx, const PQF_BUFFER *sk, const PQF_BUFFER *message, PQF_BUFFER *signature);
PQF_API int pqf_ngcc_verify(PQF_NGCC *ctx, const PQF_BUFFER *pk, const PQF_BUFFER *message, const PQF_BUFFER *signature);
/* Message length is in bits; the buffer must contain ceil(bits/8) bytes. */
PQF_API int pqf_ngcc_hash(PQF_NGCC *ctx, const PQF_BUFFER *message, uint64_t bits, PQF_BUFFER *digest);
/* side_a: 1 initiator, 0 responder. pass outputs finished=1 when upstream returns 1. */
PQF_API int pqf_ngcc_kex_init(PQF_NGCC *ctx, int side_a, PQF_BUFFER *pk, PQF_BUFFER *sk, PQF_BUFFER *state);
PQF_API int pqf_ngcc_kex_pass(PQF_NGCC *ctx, unsigned pass, const PQF_BUFFER *sk,
                             const PQF_BUFFER *peer_pk, const PQF_BUFFER *incoming,
                             PQF_BUFFER *state, PQF_BUFFER *outgoing, int *finished);
PQF_API int pqf_ngcc_kex_derive(PQF_NGCC *ctx, int side_a, const PQF_BUFFER *sk,
                               const PQF_BUFFER *peer_pk, const PQF_BUFFER *incoming,
                               const PQF_BUFFER *state, PQF_BUFFER *secret);
#ifdef __cplusplus
}
#endif
#endif
