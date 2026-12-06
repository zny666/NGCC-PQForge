/* Same labeled SHA3/SHAKE byte interface as common/hash_aes_shake.c. */
#include "hash.h"
#include "scloudplus_param_common.h"
#include <string.h>

void pqf_scloud_fused_keccak(uint64_t s[25]);
void pqf_scloud_fused_keccak2(uint64_t s[25][2]);
void pqf_scloud_fused_keccak2_squeeze(uint64_t s[25][2], uint8_t *out0,
                               uint8_t *out1, size_t blocks);

/* Short, equal-length independent inputs for the public A-matrix row XOF. */
void pqf_scloud_shake128x2(uint8_t *out0, uint8_t *out1, size_t n,
                         const uint8_t *in0, const uint8_t *in1, size_t m)
{
    uint64_t s[25][2] = {{0}};
    uint8_t block[2][SHAKE128_RATE] = {{0}};
    /* The matrix seed plus row index fits in one absorb block. */
    if (m >= SHAKE128_RATE) {
        shake128(out0, n, in0, m);
        shake128(out1, n, in1, m);
        return;
    }
    memcpy(block[0], in0, m);
    memcpy(block[1], in1, m);
    for (size_t k = 0; k < 2; ++k) {
        block[k][m] = 0x1f;
        block[k][SHAKE128_RATE - 1] |= 0x80;
        for (size_t i = 0; i < SHAKE128_RATE / 8; ++i)
            memcpy(&s[i][k], block[k] + 8 * i, 8);
    }
    /* The original block-copy order is retained for overlapping outputs. */
    uintptr_t a = (uintptr_t)out0, b = (uintptr_t)out1;
    uintptr_t distance = a >= b ? a - b : b - a;
    if (n >= SHAKE128_RATE && distance >= n) {
        size_t blocks = n / SHAKE128_RATE;
        size_t bytes = blocks * SHAKE128_RATE;
        pqf_scloud_fused_keccak2_squeeze(s, out0, out1, blocks);
        out0 += bytes;
        out1 += bytes;
        n -= bytes;
    }
    while (n) {
        pqf_scloud_fused_keccak2(s);
        size_t take = n < SHAKE128_RATE ? n : SHAKE128_RATE;
        for (size_t i = 0; i < SHAKE128_RATE / 8; ++i) {
            memcpy(block[0] + 8 * i, &s[i][0], 8);
            memcpy(block[1] + 8 * i, &s[i][1], 8);
        }
        memcpy(out0, block[0], take);
        memcpy(out1, block[1], take);
        out0 += take;
        out1 += take;
        n -= take;
    }
}

static unsigned absorb(keccak_state *st, unsigned rate,
                       const uint8_t *in, size_t len)
{
    unsigned pos = st->pos;
    uint8_t *s = (uint8_t *)st->s;
    while (len) {
        size_t take = rate - pos;
        if (take > len) take = len;
        for (size_t i = 0; i < take; ++i)
            s[pos + i] ^= in[i];
        pos += (unsigned)take;
        in += take;
        len -= take;
        if (pos == rate) {
            pqf_scloud_fused_keccak(st->s);
            pos = 0;
        }
    }
    return st->pos = pos;
}

static void finalize(keccak_state *st, unsigned rate, uint8_t domain)
{
    uint8_t *s = (uint8_t *)st->s;
    s[st->pos] ^= domain;
    s[rate - 1] ^= 0x80;
    st->pos = rate;
}

static void squeeze(uint8_t *out, size_t len, keccak_state *st,
                    unsigned rate)
{
    while (len) {
        if (st->pos == rate) {
            pqf_scloud_fused_keccak(st->s);
            st->pos = 0;
        }
        size_t take = rate - st->pos;
        if (take > len) take = len;
        memcpy(out, (uint8_t *)st->s + st->pos, take);
        st->pos += (unsigned)take;
        len -= take;
        out += take;
    }
}

#define SHAKE_API(bits, rate) \
void shake##bits##_init(keccak_state *s) { memset(s, 0, sizeof(*s)); } \
void shake##bits##_absorb(keccak_state *s, const uint8_t *in, size_t n) \
{ absorb(s, rate, in, n); } \
void shake##bits##_finalize(keccak_state *s) { finalize(s, rate, 0x1f); } \
void shake##bits##_squeeze(uint8_t *out, size_t n, keccak_state *s) \
{ squeeze(out, n, s, rate); } \
void shake##bits##_absorb_once(keccak_state *s, const uint8_t *in, size_t n) \
{ shake##bits##_init(s); absorb(s, rate, in, n); finalize(s, rate, 0x1f); } \
void shake##bits##_squeezeblocks(uint8_t *out, size_t n, keccak_state *s) \
{ squeeze(out, n * rate, s, rate); } \
void shake##bits(uint8_t *out, size_t n, const uint8_t *in, size_t m) \
{ keccak_state s; shake##bits##_absorb_once(&s, in, m); \
  squeeze(out, n, &s, rate); memset(&s, 0, sizeof(s)); }
SHAKE_API(128, SHAKE128_RATE)
SHAKE_API(256, SHAKE256_RATE)

static void labeled(uint8_t *out, size_t n, uint8_t label,
                    const uint8_t *in, size_t m)
{
    keccak_state s;
    shake256_init(&s);
    absorb(&s, SHAKE256_RATE, &label, 1);
    absorb(&s, SHAKE256_RATE, in, m);
    finalize(&s, SHAKE256_RATE, 0x1f);
    squeeze(out, n, &s, SHAKE256_RATE);
    memset(&s, 0, sizeof(s));
}

void scloudplus_F(unsigned char *out, unsigned long long n,
                  const unsigned char *in, unsigned long long m)
{ labeled(out, (size_t)n, 0x46, in, (size_t)m); }
void scloudplus_K(unsigned char *out, unsigned long long n,
                  const unsigned char *in, unsigned long long m)
{ labeled(out, (size_t)n, 0x4b, in, (size_t)m); }
void scloudplus_G(unsigned char *out, const unsigned char *in,
                  unsigned long long m)
{ labeled(out, scloudplus_G_bytes, 0x47, in, (size_t)m); }
void scloudplus_H(unsigned char *out, const unsigned char *in,
                  unsigned long long m)
{
#if scloudplus_hash_bytes == 64
    keccak_state s;
    uint8_t label = 0x48;
    shake256_init(&s);
    absorb(&s, SHA3_512_RATE, &label, 1);
    absorb(&s, SHA3_512_RATE, in, (size_t)m);
    finalize(&s, SHA3_512_RATE, 0x06);
    squeeze(out, 64, &s, SHA3_512_RATE);
    memset(&s, 0, sizeof(s));
#else
    labeled(out, scloudplus_hash_bytes, 0x48, in, (size_t)m);
#endif
}
