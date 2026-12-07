/* QingLuan API hash: identical domains, pipe prefixes and BE32 counters. */
#include "pqf_qing_hash.h"
#include "auxfunc.h"
#include "utils.h"
#include <string.h>

#undef xof_squeeze

void pqf_sm3_compress(uint32_t *, const uint8_t *, unsigned long long);
void pqf_sm3_compress4(uint32_t [8][4], const uint32_t [16][4]);

static const uint32_t iv[8] = {
    0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
    0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
};

_Static_assert(PARAM_HASH_BYTES == HASH_PIPES * 32, "whole SM3 pipes");
_Static_assert(HASH_PIPES >= 1 && HASH_PIPES <= 4, "SM3 lane count");
_Static_assert(sizeof(unsigned int) == sizeof(uint32_t), "SM3 word ABI");


#include <arm_neon.h>
static void pqf_qing_pack_states(uint32_t states[8][4], const hash_ctx_t *ctx)
{
    for(unsigned k=0;k<8;k+=4) {
        uint32x4x4_t lanes;
        for(unsigned lane=0;lane<4;++lane) {
            unsigned pipe=lane<HASH_PIPES ? lane : 0;
            lanes.val[lane]=vld1q_u32(ctx->state[pipe]+k);
        }
        vst4q_u32(states[k],lanes);
    }
}
static void pqf_qing_pack_words(uint32_t words[16][4], const hash_ctx_t *ctx,
                                 const uint8_t *shared)
{
    for(unsigned k=0;k<16;k+=4) {
        uint32x4x4_t lanes;
        for(unsigned lane=0;lane<4;++lane) {
            unsigned pipe=lane<HASH_PIPES ? lane : 0;
            const uint8_t *p=shared ? shared : ctx->buf[pipe];
            lanes.val[lane]=vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(p+k*4)));
        }
        vst4q_u32(words[k],lanes);
    }
}
static void pqf_qing_unpack_states(hash_ctx_t *ctx,const uint32_t states[8][4])
{
    for(unsigned k=0;k<8;k+=4) {
        uint32x4x4_t lanes=vld4q_u32(states[k]);
        for(unsigned pipe=0;pipe<HASH_PIPES;++pipe)
            vst1q_u32(ctx->state[pipe]+k,lanes.val[pipe]);
    }
}
static void pqf_qing_unpack_digest(uint8_t output[128],const uint32_t states[8][4])
{
    for(unsigned k=0;k<8;k+=4) {
        uint32x4x4_t lanes=vld4q_u32(states[k]);
        for(unsigned lane=0;lane<4;++lane)
            vst1q_u8(output+lane*32+k*4,
                vrev32q_u8(vreinterpretq_u8_u32(lanes.val[lane])));
    }
}

static void compress_pipes(hash_ctx_t *ctx, const uint8_t *shared)
{
#if HASH_PIPES == 1
    pqf_sm3_compress(ctx->state[0], shared ? shared : ctx->buf[0], 1);
#else
    uint32_t states[8][4], words[16][4];
    pqf_qing_pack_states(states, ctx);
    pqf_qing_pack_words(words, ctx, shared);
    pqf_sm3_compress4(states, words);
    pqf_qing_unpack_states(ctx, states);
    secure_zero(states, sizeof(states));
    secure_zero(words, sizeof(words));
#endif
}

void hash_init(hash_ctx_t *ctx)
{
    memset(ctx, 0, sizeof(*ctx));
    for (unsigned p = 0; p < HASH_PIPES; ++p)
        memcpy(ctx->state[p], iv, sizeof(iv));
#if HASH_PIPES > 1
    for (unsigned p = 0; p < HASH_PIPES; ++p)
        ctx->buf[p][0] = (uint8_t)p;
    ctx->buf_pos = 1;
    ctx->msg_len = 1;
#endif
}

void hash_update(hash_ctx_t *ctx, const uint8_t *data, size_t len)
{
    if (!len) return;
    ctx->msg_len += len;
    if (ctx->buf_pos) {
        size_t take = SM3_BLOCK_SIZE - ctx->buf_pos;
        if (take > len) take = len;
        for (unsigned p = 0; p < HASH_PIPES; ++p)
            memcpy(ctx->buf[p] + ctx->buf_pos, data, take);
        ctx->buf_pos += take;
        data += take;
        len -= take;
        if (ctx->buf_pos == SM3_BLOCK_SIZE) {
            compress_pipes(ctx, NULL);
            ctx->buf_pos = 0;
        }
    }
#if HASH_PIPES == 1
    size_t blocks = len / SM3_BLOCK_SIZE;
    if (blocks) {
        pqf_sm3_compress(ctx->state[0], data, blocks);
        data += blocks * SM3_BLOCK_SIZE;
        len -= blocks * SM3_BLOCK_SIZE;
    }
#else
    while (len >= SM3_BLOCK_SIZE) {
        compress_pipes(ctx, data);
        data += SM3_BLOCK_SIZE;
        len -= SM3_BLOCK_SIZE;
    }
#endif
    if (len) {
        for (unsigned p = 0; p < HASH_PIPES; ++p)
            memcpy(ctx->buf[p], data, len);
        ctx->buf_pos = len;
    }
}

void hash_final(hash_ctx_t *ctx, uint8_t *out)
{
    size_t rem = ctx->buf_pos;
    uint64_t bits = ctx->msg_len * 8;
    for (unsigned p = 0; p < HASH_PIPES; ++p) {
        ctx->buf[p][rem] = 0x80;
        memset(ctx->buf[p] + rem + 1, 0, 63 - rem);
    }
    if (rem >= 56) {
        compress_pipes(ctx, NULL);
        memset(ctx->buf, 0, sizeof(ctx->buf));
    }
    for (unsigned p = 0; p < HASH_PIPES; ++p) {
        u32_to_be(ctx->buf[p] + 56, (uint32_t)(bits >> 32));
        u32_to_be(ctx->buf[p] + 60, (uint32_t)bits);
    }
    compress_pipes(ctx, NULL);
    for (unsigned p = 0; p < HASH_PIPES; ++p)
        for (unsigned k = 0; k < 8; ++k)
            u32_to_be(out + p * 32 + k * 4, ctx->state[p][k]);
    /* The adapter finalizer consumes its context. Reset to empty-message state. */
    hash_init(ctx);
}

void hash_digest(uint8_t *out, const uint8_t *in, size_t inlen)
{
    hash_ctx_t ctx;
    hash_init(&ctx);
    hash_update(&ctx, in, inlen);
    hash_final(&ctx, out);
    secure_zero(&ctx, sizeof(ctx));
}

void hash_with_domain(uint8_t *out, uint8_t domain,
                      const uint8_t *in, size_t inlen)
{
    hash_ctx_t ctx;
    uint8_t length[4];
    u32_to_be(length, (uint32_t)inlen);
    hash_init(&ctx);
    hash_update(&ctx, &domain, 1);
    hash_update(&ctx, length, sizeof(length));
    hash_update(&ctx, in, inlen);
    hash_final(&ctx, out);
    secure_zero(&ctx, sizeof(ctx));
}

void sm3(const uint8_t *data, size_t len, uint8_t *out)
{
    sm3hash(256, data, (unsigned long long)len * 8, out);
}

void xof_init(xof_ctx_t *ctx)
{
    memset(ctx, 0, sizeof(*ctx));
    hash_init(&ctx->absorb);
    ctx->cache_pos = sizeof(ctx->cache);
}

void xof_absorb(xof_ctx_t *ctx, const uint8_t *data, size_t len)
{
    hash_update(&ctx->absorb, data, len);
}

void xof_finalize(xof_ctx_t *ctx)
{
    hash_final(&ctx->absorb, ctx->key);
    secure_zero(&ctx->absorb, sizeof(ctx->absorb));
    hash_init(&ctx->absorb);
    secure_zero(ctx->cache, sizeof(ctx->cache));
    memcpy(ctx->prefix, iv, sizeof(iv));
    /* Reuse only complete key blocks in this XOF context, never across calls. */
    const size_t blocks = PARAM_HASH_BYTES / SM3_BLOCK_SIZE;
    const size_t rem = PARAM_HASH_BYTES % SM3_BLOCK_SIZE;
    if (blocks) pqf_sm3_compress(ctx->prefix, ctx->key, blocks);
    memset(ctx->tail, 0, sizeof(ctx->tail));
    if (rem) memcpy(ctx->tail, ctx->key + blocks * SM3_BLOCK_SIZE, rem);
    ctx->tail[rem + 4] = 0x80;
    u32_to_be(ctx->tail + 60, (PARAM_HASH_BYTES + 4) * 8);
    ctx->counter = 0;
    ctx->cache_pos = sizeof(ctx->cache);
    ctx->finalized = 1;
}

static void xof_refill(xof_ctx_t *ctx)
{
    uint32_t states[8][4], words[16][4];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 4; ++lane)
            states[k][lane] = ctx->prefix[k];
    for (unsigned k = 0; k < 16; ++k) {
        uint32_t word = be_to_u32(ctx->tail + k * 4);
        for (unsigned lane = 0; lane < 4; ++lane)
            words[k][lane] = word;
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        words[(PARAM_HASH_BYTES % SM3_BLOCK_SIZE) / 4][lane] = ctx->counter + lane;
    pqf_sm3_compress4(states, words);
    pqf_qing_unpack_digest(ctx->cache, states);
    ctx->counter += 4;
    ctx->cache_pos = 0;
    secure_zero(states, sizeof(states));
    secure_zero(words, sizeof(words));
}

void xof_squeeze(xof_ctx_t *ctx, uint8_t *out, size_t outlen)
{
    if (!ctx->finalized) return;
    while (outlen) {
        if (ctx->cache_pos == sizeof(ctx->cache)) xof_refill(ctx);
        size_t take = sizeof(ctx->cache) - ctx->cache_pos;
        if (take > outlen) take = outlen;
        memcpy(out, ctx->cache + ctx->cache_pos, take);
        ctx->cache_pos += take;
        out += take;
        outlen -= take;
    }
}

void xof_with_domain(uint8_t *out, size_t outlen, uint8_t domain,
                     const uint8_t *in, size_t inlen)
{
    xof_ctx_t ctx;
    uint8_t length[4];
    u32_to_be(length, (uint32_t)inlen);
    xof_init(&ctx);
    xof_absorb(&ctx, &domain, 1);
    xof_absorb(&ctx, length, sizeof(length));
    xof_absorb(&ctx, in, inlen);
    xof_finalize(&ctx);
    xof_squeeze(&ctx, out, outlen);
    secure_zero(&ctx, sizeof(ctx));
}

void pqf_qing_stream_probe(const uint8_t *input,size_t length,uint8_t *output,
                            size_t first,size_t squeeze,uint32_t counter)
{
    hash_ctx_t hash; xof_ctx_t xof;
    hash_init(&hash); xof_init(&xof);
    if(first>length)first=length;
    hash_update(&hash,input,first);hash_update(&hash,input+first,length-first);
    hash_final(&hash,output);
    xof_absorb(&xof,input,first);xof_absorb(&xof,input+first,length-first);
    xof_finalize(&xof);xof.counter=counter;
    size_t pos=0;
    while(pos<squeeze) {
        size_t take=(pos%17)+1;if(take>squeeze-pos)take=squeeze-pos;
        xof_squeeze(&xof,output+PARAM_HASH_BYTES+pos,take);pos+=take;
    }
    memcpy(output+PARAM_HASH_BYTES+squeeze,&hash,sizeof(hash));
    memcpy(output+PARAM_HASH_BYTES+squeeze+sizeof(hash),&xof,sizeof(xof));
    secure_zero(&hash,sizeof(hash));secure_zero(&xof,sizeof(xof));
}
void pqf_qing_component_hash(void *p)
{
    uint8_t input[4096];for(unsigned i=0;i<sizeof(input);++i)input[i]=i*37+193;
    hash_digest(p,input,sizeof(input));
}
void pqf_qing_component_xof(void *p)
{
    uint8_t input[64];for(unsigned i=0;i<sizeof(input);++i)input[i]=i*71+17;
    xof_ctx_t ctx;xof_init(&ctx);xof_absorb(&ctx,input,sizeof(input));xof_finalize(&ctx);
    xof_squeeze(&ctx,p,4096);secure_zero(&ctx,sizeof(ctx));
}
size_t pqf_qing_probe_size(size_t squeeze)
{return PARAM_HASH_BYTES+squeeze+sizeof(hash_ctx_t)+sizeof(xof_ctx_t);}
