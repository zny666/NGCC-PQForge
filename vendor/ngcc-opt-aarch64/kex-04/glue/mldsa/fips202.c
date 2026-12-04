/* SHAKE/SHA3 byte API with the submission's state layout and namespaces.
 * The permutation is candidate-local AArch64 SHA3-extension assembly. */
#include "fips202.h"
#include <string.h>

const uint64_t KeccakF_RoundConstants[24] = {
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
void pqf_dkex_keccak(uint64_t *, const uint64_t *);
static void permute(uint64_t s[25]) {
    pqf_dkex_keccak(s, KeccakF_RoundConstants);
}
static unsigned absorb(uint64_t s[25], unsigned pos, unsigned rate,
                       const uint8_t *in, size_t len) {
    while (len) {
        size_t take = rate - pos;
        if (take > len) take = len;
        /* Load whole lanes when aligned, preserving arbitrary chunk splits. */
        while (take >= 8 && !(pos & 7)) {
            uint64_t lane;
            memcpy(&lane, in, 8);
            s[pos / 8] ^= lane;
            pos += 8; in += 8; len -= 8; take -= 8;
        }
        for (size_t i = 0; i < take; ++i, ++pos)
            s[pos / 8] ^= (uint64_t)in[i] << (8 * (pos & 7));
        in += take;
        len -= take;
        if (pos == rate) { permute(s); pos = 0; }
    }
    return pos;
}
static void finalize(uint64_t s[25], unsigned pos, unsigned rate, uint8_t domain) {
    s[pos / 8] ^= (uint64_t)domain << (8 * (pos & 7));
    s[rate / 8 - 1] ^= 1ULL << 63;
}
static unsigned squeeze(uint8_t *out, size_t len, uint64_t s[25],
                        unsigned pos, unsigned rate) {
    while (len) {
        if (pos == rate) { permute(s); pos = 0; }
        size_t take = rate - pos;
        if (take > len) take = len;
        memcpy(out, (const uint8_t *)s + pos, take);
        out += take; len -= take; pos += (unsigned)take;
    }
    return pos;
}
static void absorb_once(uint64_t s[25], unsigned rate, const uint8_t *in,
                        size_t len, uint8_t domain) {
    memset(s, 0, 25 * sizeof(*s));
    unsigned pos = absorb(s, 0, rate, in, len);
    finalize(s, pos, rate, domain);
}

#define SHAKE_API(bits, rate) \
void shake##bits##_init(keccak_state *s) { \
    memset(s, 0, sizeof(*s)); \
} \
void shake##bits##_absorb(keccak_state *s, const uint8_t *in, size_t len) { \
    s->pos = absorb(s->s, s->pos, rate, in, len); \
} \
void shake##bits##_finalize(keccak_state *s) { \
    finalize(s->s, s->pos, rate, 0x1f); s->pos = rate; \
} \
void shake##bits##_squeeze(uint8_t *out, size_t len, keccak_state *s) { \
    s->pos = squeeze(out, len, s->s, s->pos, rate); \
} \
void shake##bits##_absorb_once(keccak_state *s, const uint8_t *in, size_t len) { \
    absorb_once(s->s, rate, in, len, 0x1f); s->pos = rate; \
} \
void shake##bits##_squeezeblocks(uint8_t *out, size_t blocks, keccak_state *s) { \
    while (blocks--) { permute(s->s); memcpy(out, s->s, rate); out += rate; } \
} \
void shake##bits(uint8_t *out, size_t len, const uint8_t *in, size_t inlen) { \
    keccak_state s; shake##bits##_absorb_once(&s, in, inlen); \
    shake##bits##_squeezeblocks(out, len / rate, &s); \
    out += (len / rate) * rate; \
    shake##bits##_squeeze(out, len % rate, &s); \
}
SHAKE_API(128, SHAKE128_RATE)
SHAKE_API(256, SHAKE256_RATE)
#undef SHAKE_API

void sha3_256(uint8_t h[32], const uint8_t *in, size_t len) {
    uint64_t s[25];
    absorb_once(s, SHA3_256_RATE, in, len, 0x06);
    permute(s);
    memcpy(h, s, 32);
}
void sha3_512(uint8_t h[64], const uint8_t *in, size_t len) {
    uint64_t s[25];
    absorb_once(s, SHA3_512_RATE, in, len, 0x06);
    permute(s);
    memcpy(h, s, 64);
}
