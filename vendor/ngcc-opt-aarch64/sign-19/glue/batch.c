#include <stdint.h>
#include <string.h>
#include "params.h"
#include "hash.h"
#include "thash.h"
#include "batch.h"

#ifdef SPX_SM3
#include <arm_neon.h>
#define VR(x, n) vorrq_u32(vshlq_n_u32((x), (n)), vshrq_n_u32((x), 32 - (n)))
#define VX(a, b, c) veor3q_u32((a), (b), (c))
static uint32_t be32(const unsigned char *p)
{
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
           (uint32_t)p[2] << 8 | p[3];
}

static void sm3_four(unsigned char **out, const unsigned char **in,
                     unsigned int blocks, const spx_ctx *ctx,
                     uint32_t addr[][8], int prf)
{
    enum { LEN = 32 + 2 * SPX_N };
    unsigned char padded[4][((LEN + 8) / 64 + 1) * 64] = {{0}};
    const size_t len = 32 + (prf ? SPX_N : blocks * SPX_N);
    const size_t total = ((len + 8) / 64 + 1) * 64;
    uint32x4_t state[8];
    for (unsigned int word = 0; word < 8; ++word)
        state[word] = vdupq_n_u32(be32(ctx->state_seeded_sm3 + word * 4));
    uint64_t bytes = 0;
    for (unsigned int i = 0; i < 8; ++i)
        bytes = (bytes << 8) | ctx->state_seeded_sm3[32 + i];
    const uint64_t bits = (bytes + len) * 8;
    for (unsigned int lane = 0; lane < 4; ++lane) {
        memcpy(padded[lane], addr[lane], 32);
        memcpy(padded[lane] + 32, prf ? ctx->sk_seed : in[lane], len - 32);
        padded[lane][len] = 0x80;
        for (unsigned int i = 0; i < 8; ++i)
            padded[lane][total - 1 - i] = (unsigned char)(bits >> (8 * i));
    }
    for (size_t offset = 0; offset < total; offset += 64) {
        uint32x4_t w[68];
        for (unsigned int j = 0; j < 16; ++j) {
            uint32_t words[4];
            for (unsigned int lane = 0; lane < 4; ++lane)
                words[lane] = be32(padded[lane] + offset + j * 4);
            w[j] = vld1q_u32(words);
        }
        for (unsigned int j = 16; j < 68; ++j) {
            uint32x4_t x = VX(w[j - 16], w[j - 9], VR(w[j - 3], 15));
            w[j] = veorq_u32(VX(x, VR(x, 15), VR(x, 23)),
                             veorq_u32(VR(w[j - 13], 7), w[j - 6]));
        }
        uint32x4_t a = state[0], b = state[1], c = state[2], d = state[3];
        uint32x4_t e = state[4], f = state[5], g = state[6], h = state[7];
        for (unsigned int j = 0; j < 64; ++j) {
            uint32_t t = j < 16 ? 0x79cc4519u : 0x7a879d8au;
            unsigned int shift = j & 31;
            t = (t << shift) | (t >> ((32 - shift) & 31));
            uint32x4_t ar = VR(a, 12);
            uint32x4_t ss1 = VR(vaddq_u32(vaddq_u32(ar, e), vdupq_n_u32(t)), 7);
            uint32x4_t ff = j < 16 ? VX(a, b, c) : vbslq_u32(veorq_u32(a, b), c, b);
            uint32x4_t gg = j < 16 ? VX(e, f, g) : vbslq_u32(e, f, g);
            uint32x4_t tt1 = vaddq_u32(vaddq_u32(ff, d),
                vaddq_u32(veorq_u32(ss1, ar), veorq_u32(w[j], w[j + 4])));
            uint32x4_t tt2 = vaddq_u32(vaddq_u32(gg, h), vaddq_u32(ss1, w[j]));
            d = c; c = VR(b, 9); b = a; a = tt1;
            h = g; g = VR(f, 19); f = e; e = VX(tt2, VR(tt2, 9), VR(tt2, 17));
        }
        state[0] = veorq_u32(state[0], a); state[1] = veorq_u32(state[1], b);
        state[2] = veorq_u32(state[2], c); state[3] = veorq_u32(state[3], d);
        state[4] = veorq_u32(state[4], e); state[5] = veorq_u32(state[5], f);
        state[6] = veorq_u32(state[6], g); state[7] = veorq_u32(state[7], h);
    }
    for (unsigned int word = 0; word < SPX_N / 4; ++word) {
        uint32_t values[4];
        vst1q_u32(values, state[word]);
        for (unsigned int lane = 0; lane < 4; ++lane)
            for (unsigned int byte = 0; byte < 4; ++byte)
                out[lane][word * 4 + byte] = (unsigned char)(values[lane] >> (24 - byte * 8));
    }
}
#endif

#ifdef SPX_SHAKE
void pqf_phoenix_keccakx2(uint64_t state[25][2], const uint64_t rc[24]);
#define DECL_PAIR(n, b) \
void pqf_phoenix_pair##n##_##b(unsigned char **, const unsigned char **, \
                             const unsigned char *, uint32_t (*)[8], const uint64_t *);
DECL_PAIR(16, 1)
DECL_PAIR(16, 2)
DECL_PAIR(24, 1)
DECL_PAIR(24, 2)
DECL_PAIR(32, 1)
DECL_PAIR(32, 2)
DECL_PAIR(48, 1)
static const uint64_t rc[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL,
    0x800000000000808aULL, 0x8000000080008000ULL,
    0x000000000000808bULL, 0x0000000080000001ULL,
    0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008aULL, 0x0000000000000088ULL,
    0x0000000080008009ULL, 0x000000008000000aULL,
    0x000000008000808bULL, 0x800000000000008bULL,
    0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL,
    0x000000000000800aULL, 0x800000008000000aULL,
    0x8000000080008081ULL, 0x8000000000008080ULL,
    0x0000000080000001ULL, 0x8000000080008008ULL
};

static void shake_pair(unsigned char **out, const unsigned char **in,
                       unsigned int blocks, const spx_ctx *ctx,
                       uint32_t addr[][8], int prf)
{
    const unsigned char *secrets[2] = {ctx->sk_seed, ctx->sk_seed};
    if (prf) in = secrets;
#define SHORT_PAIR(n) \
    if (prf || blocks == 1) { \
        pqf_phoenix_pair##n##_1(out, in, ctx->pub_seed, addr, rc); return; \
    }
#if SPX_N == 16
    SHORT_PAIR(16)
    pqf_phoenix_pair16_2(out, in, ctx->pub_seed, addr, rc);
    return;
#elif SPX_N == 24
    SHORT_PAIR(24)
    pqf_phoenix_pair24_2(out, in, ctx->pub_seed, addr, rc);
    return;
#elif SPX_N == 32
    SHORT_PAIR(32)
    pqf_phoenix_pair32_2(out, in, ctx->pub_seed, addr, rc);
    return;
#elif SPX_N == 48
    SHORT_PAIR(48)
#endif
    enum { RATE = 136, MAX = SPX_N + 32 + 2 * SPX_N };
    uint8_t input[2][((MAX / RATE) + 1) * RATE];
    uint64_t state[25][2] = {{0}};
    const size_t len = SPX_N + 32 + (prf ? SPX_N : blocks * SPX_N);
    const size_t padded = (len / RATE + 1) * RATE;
    memset(input, 0, sizeof(input));
    for (unsigned int lane = 0; lane < 2; ++lane) {
        memcpy(input[lane], ctx->pub_seed, SPX_N);
        memcpy(input[lane] + SPX_N, addr[lane], 32);
        memcpy(input[lane] + SPX_N + 32,
               prf ? ctx->sk_seed : in[lane], len - SPX_N - 32);
        input[lane][len] = 0x1f;
        input[lane][padded - 1] |= 0x80;
    }
    for (size_t offset = 0; offset < padded; offset += RATE) {
        for (unsigned int word = 0; word < RATE / 8; ++word)
            for (unsigned int lane = 0; lane < 2; ++lane) {
                uint64_t x;
                memcpy(&x, input[lane] + offset + word * 8, 8);
                state[word][lane] ^= x;
            }
        pqf_phoenix_keccakx2(state, rc);
    }
    for (unsigned int lane = 0; lane < 2; ++lane)
        for (unsigned int word = 0; word < SPX_N / 8; ++word)
            memcpy(out[lane] + 8 * word, &state[word][lane], 8);
}
#endif

void pqf_thash_batch(unsigned char **out, const unsigned char **in,
                     unsigned int blocks, const spx_ctx *ctx,
                     uint32_t addr[][8], unsigned int count)
{
    unsigned int lane = 0;
#ifdef SPX_SM3
    if (blocks <= 2)
        for (; lane + 3 < count; lane += 4)
            sm3_four(out + lane, in + lane, blocks, ctx, addr + lane, 0);
#endif
#ifdef SPX_SHAKE
    if (blocks <= 2)
        for (; lane + 1 < count; lane += 2)
            shake_pair(out + lane, in + lane, blocks, ctx, addr + lane, 0);
#endif
    for (; lane < count; ++lane)
        thash(out[lane], in[lane], blocks, ctx, addr[lane]);
}

void pqf_prf_batch(unsigned char **out, const spx_ctx *ctx,
                   uint32_t addr[][8], unsigned int count)
{
    unsigned int lane = 0;
#ifdef SPX_SM3
    for (; lane + 3 < count; lane += 4)
        sm3_four(out + lane, 0, 1, ctx, addr + lane, 1);
#endif
#ifdef SPX_SHAKE
    for (; lane + 1 < count; lane += 2)
        shake_pair(out + lane, 0, 1, ctx, addr + lane, 1);
#endif
    for (; lane < count; ++lane)
        prf_addr(out[lane], ctx, addr[lane]);
}
