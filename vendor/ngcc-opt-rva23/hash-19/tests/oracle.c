/* Independent oracle for the paired MoFang DBL kernel, re-derived from the
 * published reference encrypt2 / MessageExpansion2 / MoFang_BC_2_DBL. */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define ROUND 16
static const int rhoy0[3][3] = {{0,3,6},{9,12,15},{18,21,24}};
static const int rhoy1[3][3] = {{0,24,48},{8,32,56},{16,40,7}};
static const int rhok[2][3][3] = {{{1,5,11},{17,0,31},{41,47,59}},
                                  {{3,7,19},{43,53,61},{0,29,37}}};
static const uint64_t ct[24] = {
    0x24,0x3f,0x6a,0x88,0x85,0xa3,0x08,0xd3,0x13,0x19,0x8a,0x2e,
    0x03,0x70,0x73,0x44,0xa4,0x09,0x38,0x22,0x29,0x9f,0x31,0xd0};

static uint64_t rotl(uint64_t x, int s)
{
    unsigned a = (unsigned)s & 63U;
    return a ? ((x << a) | (x >> (64 - a))) : x;
}

static void sbox(uint64_t *s)
{
    uint64_t i0 = s[0], i1 = s[1], i2 = s[2];
    uint64_t o0 = (i1 & i2) ^ i0;
    uint64_t o1 = (o0 & i2) ^ i1;
    uint64_t o2 = (o0 | o1) ^ i2;
    s[0] = o0; s[1] = o1; s[2] = o2;
}

static void expansion(uint64_t k0[3][3], uint64_t k1[3][3], uint64_t k2[3][3], int r)
{
    uint64_t t[3][3];
    int i, j;
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) t[i][j] = k0[j][(2*i+j)%3];
    memcpy(k0, t, sizeof t);
    sbox(k1[0]);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) t[i][j] = k1[(i+2*j)%3][i];
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) k1[i][j] = rotl(t[i][j], rhok[0][i][j]);
    sbox(k2[0]);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) t[i][j] = k2[j][(2*i+j)%3];
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) k2[i][j] = rotl(t[i][j], rhok[1][i][j]);
    k2[0][0] ^= ct[r];
}

static void encrypt2(uint64_t st[3][3], uint64_t k0[3][3], uint64_t k1[3][3], uint64_t k2[3][3])
{
    int r, i, j;
    uint64_t tmp[3];
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) st[i][j] ^= k0[i][j] ^ k1[i][j] ^ k2[i][j];
    for (r = 0; r < ROUND; r++) {
        expansion(k0, k1, k2, r);
        for (i = 0; i < 3; i++) sbox(st[i]);
        for (j = 0; j < 3; j++) tmp[j] = st[0][j] ^ st[1][j] ^ st[2][j];
        { uint64_t a = tmp[2], b = tmp[2] ^ tmp[0], c = tmp[1];
          for (i = 0; i < 3; i++) { st[i][0] ^= a; st[i][1] ^= b; st[i][2] ^= c; } }
        for (i = 0; i < 3; i++) for (j = 0; j < 3; j++)
            st[i][j] = rotl(st[i][j], (r % 2 == 0) ? rhoy0[i][j] : rhoy1[i][j]);
        for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) st[i][j] ^= k0[i][j] ^ k1[i][j] ^ k2[i][j];
    }
}

static void ref_dbl(const uint64_t g[3][3], const uint64_t h[3][3],
                    const uint64_t m[2][3][3], uint64_t og[3][3], uint64_t oh[3][3])
{
    uint64_t st[3][3], k0[3][3], k1[3][3], k2[3][3];
    int i, j;
    memcpy(st, g, sizeof st); memcpy(k0, h, sizeof k0);
    memcpy(k1, m[0], sizeof k1); memcpy(k2, m[1], sizeof k2);
    encrypt2(st, k0, k1, k2);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) og[i][j] = st[i][j] ^ g[i][j];
    memcpy(st, g, sizeof st); memcpy(k0, h, sizeof k0);
    memcpy(k1, m[0], sizeof k1); memcpy(k2, m[1], sizeof k2);
    st[2][2] ^= 1;
    encrypt2(st, k0, k1, k2);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) oh[i][j] = st[i][j] ^ g[i][j];
    oh[2][2] ^= 1;
}

extern void pqf_mofang_dbl(void *, void *, void *, void *, void *, const uint64_t *);

static uint64_t rs = 0x243f6a8885a308d3ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(void)
{
    int t, i, j, fail = 0;
    for (t = 0; t < 300; t++) {
        uint64_t g[3][3], h[3][3], m[2][3][3], og[3][3], oh[3][3], rg[3][3], rh[3][3];
        for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) {
            g[i][j] = rnd(); h[i][j] = rnd(); m[0][i][j] = rnd(); m[1][i][j] = rnd();
        }
        ref_dbl(g, h, m, rg, rh);
        pqf_mofang_dbl(g, h, m, og, oh, ct);
        if (memcmp(rg, og, sizeof rg) || memcmp(rh, oh, sizeof rh)) {
            printf("FAIL trial %d\n", t);
            for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) {
                if (rg[i][j] != og[i][j]) printf("  g[%d][%d] ref=%016llx got=%016llx\n", i, j,
                    (unsigned long long)rg[i][j], (unsigned long long)og[i][j]);
                if (rh[i][j] != oh[i][j]) printf("  h[%d][%d] ref=%016llx got=%016llx\n", i, j,
                    (unsigned long long)rh[i][j], (unsigned long long)oh[i][j]);
            }
            if (++fail > 2) break;
        }
    }
    printf(fail ? "MOFANG ORACLE FAILURES: %d\n" : "MOFANG ORACLE OK (300 random paired states)\n", fail);
    return fail ? 1 : 0;
}
