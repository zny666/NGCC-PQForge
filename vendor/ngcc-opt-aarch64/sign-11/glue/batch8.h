#ifndef PQF_FLEXTREE_BATCH8_H
#define PQF_FLEXTREE_BATCH8_H

#include <stdint.h>
#include <string.h>
#include "context.h"

void pqf_sm3_compress(uint32_t *, const unsigned char *, unsigned long long);
void pqf_sm3_compress8(uint32_t [8][8], const uint32_t [16][8]);

static const uint32_t pqf_iv8[8] = {
    0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
    0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
};

static void pqf_store32_8(unsigned char *p, uint32_t x)
{
    p[0] = x >> 24; p[1] = x >> 16; p[2] = x >> 8; p[3] = x;
}

/* Eight independent fixed-size hashes, preserving the ICCS XOF counters. */
static __attribute__((always_inline)) inline void
pqf_hash8(unsigned char *out[8], const unsigned char *in[8],
                      unsigned blocks, const spx_ctx *ctx,
                      const uint32_t addr[8][8], int prf)
{
    unsigned char msg[8][256] = {{0}};
    const unsigned bytes = SPX_N + 32 + (prf ? SPX_N : blocks * SPX_N);
    const unsigned hashes = SPX_N > 32 ? (SPX_N + 31) / 32 : 1;
    const unsigned length = bytes + (SPX_N > 32 ? 4 : 0);
    const unsigned padded = (length + 9 + 63) & ~63u;
    uint32_t prefix[8];
    memcpy(prefix, pqf_iv8, sizeof(prefix));
    unsigned first = 0;
#if SPX_N == 64
    /* The public seed fills an entire invariant compression block. */
    pqf_sm3_compress(prefix, ctx->pub_seed, 1);
    first = 64;
#endif
    for (unsigned l = 0; l < 8; ++l) {
        memcpy(msg[l], ctx->pub_seed, SPX_N);
        memcpy(msg[l] + SPX_N, addr[l], 32);
        memcpy(msg[l] + SPX_N + 32, prf ? ctx->sk_seed : in[l],
               prf ? SPX_N : blocks * SPX_N);
        msg[l][length] = 0x80;
        pqf_store32_8(msg[l] + padded - 4, length * 8);
    }
    uint32_t saved[8][8], state[8][8], words[16][8];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned l = 0; l < 8; ++l) saved[k][l] = prefix[k];
    /* Full input blocks precede the varying XOF counter and are shared. */
    const unsigned split = SPX_N > 32 ? (bytes / 64) * 64 : first;
    for (unsigned pos = first; pos < split; pos += 64) {
        for (unsigned k = 0; k < 16; ++k)
            for (unsigned l = 0; l < 8; ++l) {
                uint32_t x;
                memcpy(&x, msg[l] + pos + 4*k, 4);
                words[k][l] = __builtin_bswap32(x);
            }
        pqf_sm3_compress8(saved, words);
    }
    for (unsigned h = 0; h < hashes; ++h) {
#if SPX_N > 32
        for (unsigned l = 0; l < 8; ++l) pqf_store32_8(msg[l] + bytes, h + 1);
#endif
        memcpy(state, saved, sizeof(state));
        for (unsigned pos = split; pos < padded; pos += 64) {
            for (unsigned k = 0; k < 16; ++k)
                for (unsigned l = 0; l < 8; ++l) {
                    uint32_t x;
                    memcpy(&x, msg[l] + pos + 4*k, 4);
                    words[k][l] = __builtin_bswap32(x);
                }
            pqf_sm3_compress8(state, words);
        }
        const unsigned n = SPX_N - h*32 < 32 ? SPX_N - h*32 : 32;
        for (unsigned l = 0; l < 8; ++l)
            for (unsigned b = 0; b < n; ++b)
                out[l][h*32+b] = state[b/4][l] >> (24-8*(b%4));
    }
}
#endif
