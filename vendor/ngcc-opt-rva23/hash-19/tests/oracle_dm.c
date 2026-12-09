/* Independent oracle for the single-state MoFang DM kernel (encrypt1). */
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
    uint64_t o0 = (i1 & i2) ^ i0, o1 = (o0 & i2) ^ i1, o2 = (o0 | o1) ^ i2;
    s[0] = o0; s[1] = o1; s[2] = o2;
}
static void exp1(uint64_t k0[3][3], uint64_t k1[3][3], int r)
{
    uint64_t t[3][3]; int i, j;
    sbox(k0[0]);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) t[i][j] = k0[j][(j+2*i)%3];
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) k0[i][j] = rotl(t[i][j], rhok[0][i][j]);
    sbox(k1[0]);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) t[i][j] = k1[(i+2*j)%3][i];
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) k1[i][j] = rotl(t[i][j], rhok[1][i][j]);
    k1[0][0] ^= ct[r];
}
static void ref_dm(uint64_t state[3][3], const uint64_t key[2][3][3])
{
    uint64_t s[3][3], k0[3][3], k1[3][3], tmp[3];
    int r, i, j;
    memcpy(s, state, sizeof s); memcpy(k0, key[0], sizeof k0); memcpy(k1, key[1], sizeof k1);
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) s[i][j] ^= k0[i][j] ^ k1[i][j];
    for (r = 0; r < ROUND; r++) {
        exp1(k0, k1, r);
        for (i = 0; i < 3; i++) sbox(s[i]);
        for (j = 0; j < 3; j++) tmp[j] = s[0][j] ^ s[1][j] ^ s[2][j];
        { uint64_t a = tmp[2], b = tmp[2] ^ tmp[0], c = tmp[1];
          for (i = 0; i < 3; i++) { s[i][0] ^= a; s[i][1] ^= b; s[i][2] ^= c; } }
        for (i = 0; i < 3; i++) for (j = 0; j < 3; j++)
            s[i][j] = rotl(s[i][j], (r % 2 == 0) ? rhoy0[i][j] : rhoy1[i][j]);
        for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) s[i][j] ^= k0[i][j] ^ k1[i][j];
    }
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) state[i][j] ^= s[i][j];
}

extern void pqf_mofang_dm(void *, const void *, const uint64_t *);

static uint64_t rs = 0x6a09e667f3bcc908ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(void)
{
    int t, i, j, fail = 0;
    for (t = 0; t < 300; t++) {
        uint64_t st[3][3], key[2][3][3], ref[3][3];
        for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) {
            st[i][j] = rnd(); key[0][i][j] = rnd(); key[1][i][j] = rnd();
        }
        memcpy(ref, st, sizeof ref);
        ref_dm(ref, key);
        pqf_mofang_dm(st, key, ct);
        if (memcmp(ref, st, sizeof ref)) {
            printf("FAIL trial %d\n", t);
            for (i = 0; i < 3; i++) for (j = 0; j < 3; j++)
                if (ref[i][j] != st[i][j]) printf("  [%d][%d] ref=%016llx got=%016llx\n", i, j,
                    (unsigned long long)ref[i][j], (unsigned long long)st[i][j]);
            if (++fail > 2) break;
        }
    }
    printf(fail ? "DM ORACLE FAILURES: %d\n" : "DM ORACLE OK (300 random states)\n", fail);
    return fail ? 1 : 0;
}
