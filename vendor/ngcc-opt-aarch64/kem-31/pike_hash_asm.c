#include <pike_hash.h>
#include <stdint.h>
#include <string.h>

#if PIKE_XOF_BACKEND != PIKE_XOF_BACKEND_SM3
#error "This overlay preserves the submitted SM3 backend"
#endif

void pqf_sm3_compress(unsigned int *, const unsigned char *,
                      unsigned long long);

static void store_be32(unsigned char *out, uint32_t x)
{
    out[0] = x >> 24;
    out[1] = x >> 16;
    out[2] = x >> 8;
    out[3] = x;
}

/* Preserve the byte-oriented SM3 padding, including the full 64-bit length.
 * The ICCS helper XOF has a different bit-string length contract. */
static void sm3_hash_bytes(unsigned char out[32], const unsigned char *msg,
                           size_t msg_len)
{
    uint32_t digest[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    unsigned char block[64] = {0};
    uint64_t bit_len = (uint64_t)msg_len * 8;
    size_t full_blocks = msg_len / 64;
    size_t remaining = msg_len % 64;
    if (full_blocks != 0)
        pqf_sm3_compress(digest, msg, full_blocks);
    memcpy(block, msg + full_blocks * 64, remaining);
    block[remaining] = 0x80;
    if (remaining >= 56) {
        pqf_sm3_compress(digest, block, 1);
        memset(block, 0, sizeof(block));
    }
    store_be32(block + 56, bit_len >> 32);
    store_be32(block + 60, bit_len);
    pqf_sm3_compress(digest, block, 1);
    for (int i = 0; i < 8; ++i)
        store_be32(out + 4 * i, digest[i]);
}

static void sm3_stream_refill(pike_xof_ctx_t *ctx)
{
    unsigned char msg[ctx->seed_len + 4];
    memcpy(msg, ctx->seed, ctx->seed_len);
    store_be32(msg + ctx->seed_len, ctx->counter);
    sm3_hash_bytes(ctx->block, msg, ctx->seed_len + 4);
    ctx->counter++;
    ctx->block_pos = 0;
}

int pike_xof(unsigned char *out, size_t outlen, const unsigned char *in,
             size_t inlen)
{
    pike_xof_ctx_t ctx;
    pike_xof_stream_init(&ctx, in, inlen);
    pike_xof_stream_squeeze(&ctx, out, outlen);
    pike_xof_stream_release(&ctx);
    return 0;
}

int pike_hash_256(unsigned char *out, const unsigned char *in, size_t inlen)
{
    sm3_hash_bytes(out, in, inlen);
    return 0;
}

void pike_xof_stream_init(pike_xof_ctx_t *ctx, const unsigned char *seed,
                          size_t seed_len)
{
    ctx->seed = seed;
    ctx->seed_len = seed_len;
    ctx->counter = 1;
    ctx->block_pos = sizeof(ctx->block);
}

void pike_xof_stream_squeeze(pike_xof_ctx_t *ctx, unsigned char *out,
                             size_t outlen)
{
    while (outlen != 0) {
        const size_t block_len = sizeof(ctx->block);
        if (ctx->block_pos == block_len)
            sm3_stream_refill(ctx);
        size_t take = block_len - ctx->block_pos;
        if (take > outlen)
            take = outlen;
        memcpy(out, ctx->block + ctx->block_pos, take);
        out += take;
        outlen -= take;
        ctx->block_pos += take;
    }
}

void pike_xof_stream_release(pike_xof_ctx_t *ctx)
{
    (void)ctx;
}
