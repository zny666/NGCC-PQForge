/* Forced before the submission's hash.h: all core TUs use this private ABI. */
#ifndef __ASSEMBLER__
#ifndef QINGLUAN_HASH_H
#define QINGLUAN_HASH_H

#include "params.h"
#include <stddef.h>
#include <stdint.h>

#define SM3_BLOCK_SIZE 64
#define SM3_DIGEST_SIZE 32
#define HASH_PIPES ((PARAM_HASH_BYTES + SM3_DIGEST_SIZE - 1) / SM3_DIGEST_SIZE)

typedef struct {
    uint32_t state[HASH_PIPES][8];
    uint8_t buf[HASH_PIPES][SM3_BLOCK_SIZE];
    size_t buf_pos;
    uint64_t msg_len;
} hash_ctx_t;

typedef struct {
    hash_ctx_t absorb;
    uint8_t key[PARAM_HASH_BYTES];
    uint32_t prefix[8];
    uint8_t tail[SM3_BLOCK_SIZE];
    uint32_t counter;
    uint8_t cache[4 * SM3_DIGEST_SIZE];
    size_t cache_pos;
    uint8_t finalized;
} xof_ctx_t;

void hash_init(hash_ctx_t *);
void hash_update(hash_ctx_t *, const uint8_t *, size_t);
void hash_final(hash_ctx_t *, uint8_t *);
void hash_digest(uint8_t *, const uint8_t *, size_t);
void hash_with_domain(uint8_t *, uint8_t, const uint8_t *, size_t);
void sm3(const uint8_t *, size_t, uint8_t *);
void xof_init(xof_ctx_t *);
void xof_absorb(xof_ctx_t *, const uint8_t *, size_t);
void xof_finalize(xof_ctx_t *);
void xof_squeeze(xof_ctx_t *, uint8_t *, size_t);
void xof_with_domain(uint8_t *, size_t, uint8_t, const uint8_t *, size_t);

/* Rejection samplers request one byte at a time. Keep their draw order while
 * bypassing the out-of-line memcpy path for bytes already in this context. */
static inline void pqf_qing_squeeze(xof_ctx_t *ctx, uint8_t *out, size_t len)
{
    if (len == 1 && ctx->finalized && ctx->cache_pos < sizeof(ctx->cache)) {
        *out = ctx->cache[ctx->cache_pos++];
        return;
    }
    xof_squeeze(ctx, out, len);
}
#define xof_squeeze(ctx, out, len) pqf_qing_squeeze(ctx, out, len)

#endif
#endif
