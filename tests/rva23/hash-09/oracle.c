/* Independent oracle for the Eijen RVV permutation. */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define ROUNDS 16
static const uint64_t RC0[16] = {
    0x243F6A8885A308D3ULL,0xA4093822299F31D0ULL,0x452821E638D01377ULL,0xC0AC29B7C97C50DDULL,
    0x9216D5D98979FB1BULL,0x2FFD72DBD01ADFB7ULL,0xBA7C9045F12C7F99ULL,0x0801F2E2858EFC16ULL,
    0xA458FEA3F4933D7EULL,0x718BCD5882154AEEULL,0x9C30D5392AF26013ULL,0xCA417918B8DB38EFULL,
    0x6C9E0E8BB01E8A3EULL,0x78AF2FDA55605C60ULL,0x5748986263E81440ULL,0xB4CC5C341141E8CEULL};
static const uint64_t RC1[16] = {
    0x13198A2E03707344ULL,0x082EFA98EC4E6C89ULL,0xBE5466CF34E90C6CULL,0x3F84D5B5B5470917ULL,
    0xD1310BA698DFB5ACULL,0xB8E1AFED6A267E96ULL,0x24A19947B3916CF7ULL,0x636920D871574E69ULL,
    0x0D95748F728EB658ULL,0x7B54A41DC25A59B5ULL,0xC5D1B023286085F0ULL,0x8E79DCB0603A180EULL,
    0xD71577C1BD314B27ULL,0xE65525F3AA55AB94ULL,0x55CA396A2AAB10B6ULL,0xA15486AF7C72E993ULL};

static uint64_t rotl(uint64_t x, unsigned n)
{
    n &= 63U;
    return n ? ((x << n) | (x >> (64 - n))) : x;
}

static void mixquad(uint64_t *a, uint64_t *b, uint64_t *c, uint64_t *d,
                    int r0, int r1, int r2, int r3, int r4, int r5, uint64_t rc)
{
    *a = *a + *b;
    *d ^= *a; *d = rotl(*d, r0);
    *a = rotl(*a, r4) ^ rc;
    *c = *c + *d;
    *b ^= *c; *b = rotl(*b, r1);
    *c = rotl(*c, r5);
    *a = *a + *b;
    *d ^= *a; *d = rotl(*d, r2);
    *c = *c + *d;
    *b ^= *c; *b = rotl(*b, r3);
}

static void sigma(uint64_t s[32])
{
    uint64_t t;
    t = s[0]; s[0] = s[22]; s[22] = s[17]; s[17] = s[16]; s[16] = s[6]; s[6] = s[1]; s[1] = t;
    t = s[2]; s[2] = s[29]; s[29] = s[28]; s[28] = s[18]; s[18] = s[13]; s[13] = s[12]; s[12] = t;
    t = s[3]; s[3] = s[19]; s[19] = t;
    t = s[4]; s[4] = s[26]; s[26] = s[21]; s[21] = s[20]; s[20] = s[10]; s[10] = s[5]; s[5] = t;
    t = s[7]; s[7] = s[23]; s[23] = t;
    t = s[8]; s[8] = s[30]; s[30] = s[25]; s[25] = s[24]; s[24] = s[14]; s[14] = s[9]; s[9] = t;
    t = s[11]; s[11] = s[27]; s[27] = t;
    t = s[15]; s[15] = s[31]; s[31] = t;
}

static void ref_perm(uint64_t s[32])
{
    int r, i, col;
    for (r = 0; r < ROUNDS; r++) {
        for (i = 0; i < 16; i += 4)
            mixquad(&s[i], &s[i+1], &s[i+2], &s[i+3], 36, 54, 45, 44, 18, 9, RC0[r]);
        for (i = 16; i < 32; i += 4)
            mixquad(&s[i], &s[i+1], &s[i+2], &s[i+3], 56, 46, 54, 34, 19, 51, RC1[r]);
        sigma(s);
        for (col = 0; col < 8; col++) {
            int b = col * 4;
            uint64_t x = s[b] ^ s[b+1] ^ s[b+2] ^ s[b+3];
            s[b] ^= x; s[b+1] ^= x; s[b+2] ^= x; s[b+3] ^= x;
        }
        sigma(s);
    }
}

extern void pqf_eijen_perm(uint64_t *);

static uint64_t rs = 0x243f6a8885a308d3ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(void)
{
    int t, i, fail = 0;
    for (t = 0; t < 300; t++) {
        uint64_t a[32], b[32];
        for (i = 0; i < 32; i++) a[i] = b[i] = rnd();
        ref_perm(a);
        pqf_eijen_perm(b);
        if (memcmp(a, b, sizeof a)) {
            printf("FAIL trial %d\n", t);
            for (i = 0; i < 32; i++) if (a[i] != b[i])
                printf("  s[%2d] ref=%016llx got=%016llx\n", i,
                       (unsigned long long)a[i], (unsigned long long)b[i]);
            if (++fail > 1) break;
        }
    }
    printf(fail ? "EIJEN ORACLE FAILURES: %d\n" : "EIJEN ORACLE OK (300 random states)\n", fail);
    return fail ? 1 : 0;
}
