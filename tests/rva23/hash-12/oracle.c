/* Independent oracle for the Iphe RV64 overlay: reference permutation,
 * reference absorb, and round-count variants. */
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>

typedef uint64_t word_t;

static const word_t C[26] = {
    UINT64_C(0x243f6a8885a308d3), UINT64_C(0x13198a2e03707344),
    UINT64_C(0xa4093822299f31d0), UINT64_C(0x082efa98ec4e6c89),
    UINT64_C(0x452821e638d01377), UINT64_C(0xbe5466cf34e90c6c),
    UINT64_C(0xc0ac29b7c97c50dd), UINT64_C(0x3f84d5b5b5470917),
    UINT64_C(0x9216d5d98979fb1b), UINT64_C(0xd1310ba698dfb5ac),
    UINT64_C(0x2ffd72dbd01adfb7), UINT64_C(0xb8e1afed6a267e96),
    UINT64_C(0xba7c9045f12c7f99), UINT64_C(0x24a19947b3916cf7),
    UINT64_C(0x0801f2e2858efc16), UINT64_C(0x636920d871574e69),
    UINT64_C(0xa458fea3f4933d7e), UINT64_C(0x0d95748f728eb658),
    UINT64_C(0x718bcd5882154aee), UINT64_C(0x7b54a41dc25a59b5),
    UINT64_C(0x9c30d5392af26013), UINT64_C(0xc5d1b023286085f0),
    UINT64_C(0xca417918b8db38ef), UINT64_C(0x8e79dcb0603a180e),
    UINT64_C(0x6c9e0e8bb01e8a3e), UINT64_C(0xd71577c1bd314b27)
};

static word_t rotl64(word_t x, unsigned n)
{
    return (x << n) | (x >> (64U - n));
}

static word_t S(const word_t *x, int k)
{
    k /= 2;
    return k ? ((k & 10) ? S(x, k) ^ S(x + k, k) : S(x, k) + S(x + k, k)) : *x;
}

/* Reference permutation restricted to the first `rounds` rounds. */
static void ref_rounds(word_t x[32], int rounds)
{
    word_t y[32];
    int r, i, j, k, l, g;

    for (r = 0; r < rounds; r++) {
        for (i = 0; i < 5; i++) {
            g = 2 << i;
            for (j = 0; j < 32; j += g)
                x[j] ^= C[j / g] ^ C[16 + i] ^ C[21 + r];
            for (j = 0; j < 32; j += g) {
                word_t s = S(x + j, g);
                l = j;
                for (k = 32; k > (l | g); ) { k >>= 1; l ^= k; }
                for (k = 0; k < g; k++) {
                    if (k == 0) y[l] = x[l] + 3U * s;
                    else y[l + k] = x[l + k] ^ (s + (s << (k + 1)));
                }
            }
            for (j = 0; j < 32; j++)
                y[j] = rotl64(y[j], (unsigned)((7 * j % 32) + 16));
            for (j = 0; j < 32; j++)
                x[j / 2 + (j % 2) * 16] = y[j];
        }
    }
}

static unsigned char reverse8(unsigned char x)
{
    x = (unsigned char)(((x & 0xf0U) >> 4) | ((x & 0x0fU) << 4));
    x = (unsigned char)(((x & 0xccU) >> 2) | ((x & 0x33U) << 2));
    return (unsigned char)(((x & 0xaaU) >> 1) | ((x & 0x55U) << 1));
}

static void ref_absorb(word_t *state, const unsigned char *msg, unsigned count)
{
    unsigned i, b;
    for (i = 0; i < count; i++) {
        word_t w = 0;
        for (b = 0; b < 8U; b++)
            w |= (word_t)reverse8(msg[8U * i + b]) << (8U * b);
        state[i] ^= w;
    }
}

extern void pqf_iphe(void *, const void *);
extern void pqf_iphe_rounds(void *, const void *, unsigned);
extern void pqf_iphe_absorb(void *, const void *, unsigned);

static uint64_t rs = 0x243f6a8885a308d3ULL;
static uint64_t rnd(void)
{
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}

int main(void)
{
    int fail = 0, t, n;
    unsigned c;

    /* 1. permutation, every round count 0..5, plus invalid counts. */
    for (t = 0; t < 400; t++) {
        for (n = 0; n <= 5; n++) {
            word_t a[32], b[32];
            int i;
            for (i = 0; i < 32; i++) a[i] = b[i] = rnd();
            ref_rounds(a, n);
            pqf_iphe_rounds(b, C, (unsigned)n);
            if (memcmp(a, b, sizeof a)) {
                printf("FAIL rounds=%d trial=%d\n", n, t); fail++; break;
            }
        }
    }
    /* pqf_iphe must equal 5 rounds. */
    for (t = 0; t < 200; t++) {
        word_t a[32], b[32];
        int i;
        for (i = 0; i < 32; i++) a[i] = b[i] = rnd();
        ref_rounds(a, 5);
        pqf_iphe(b, C);
        if (memcmp(a, b, sizeof a)) { printf("FAIL pqf_iphe trial=%d\n", t); fail++; }
    }
    /* Invalid round counts must not touch the state. */
    for (n = 6; n < 12; n++) {
        word_t a[32], b[32];
        int i;
        for (i = 0; i < 32; i++) a[i] = b[i] = rnd();
        pqf_iphe_rounds(b, C, (unsigned)n);
        if (memcmp(a, b, sizeof a)) { printf("FAIL invalid rounds=%d\n", n); fail++; }
    }

    /* 2. absorb, every count 0..23, random state and message. */
    for (t = 0; t < 300; t++) {
        for (c = 0; c <= 23; c++) {
            word_t a[32], b[32];
            unsigned char msg[184];
            unsigned i;
            for (i = 0; i < 32; i++) a[i] = b[i] = rnd();
            for (i = 0; i < sizeof msg; i++) msg[i] = (unsigned char)rnd();
            ref_absorb(a, msg, c);
            pqf_iphe_absorb(b, msg, c);
            if (memcmp(a, b, sizeof a)) {
                printf("FAIL absorb count=%u trial=%d\n", c, t); fail++; break;
            }
        }
    }
    /* Invalid absorb counts must not touch the state. */
    for (c = 24; c < 30; c++) {
        word_t a[32], b[32];
        unsigned char msg[184];
        unsigned i;
        for (i = 0; i < 32; i++) a[i] = b[i] = rnd();
        for (i = 0; i < sizeof msg; i++) msg[i] = (unsigned char)rnd();
        pqf_iphe_absorb(b, msg, c);
        if (memcmp(a, b, sizeof a)) { printf("FAIL invalid absorb=%u\n", c); fail++; }
    }

    printf(fail ? "ORACLE FAILURES: %d\n" : "ORACLE OK (permutation 0..5 rounds, absorb 0..23 words, invalid counts inert)\n", fail);
    return fail ? 1 : 0;
}
