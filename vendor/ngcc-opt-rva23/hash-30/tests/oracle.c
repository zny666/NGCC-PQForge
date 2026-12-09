/* Independent oracle for the ZuD RVV leaf: reference roundStep re-derived from
 * the published plain implementation, for both 1280 (5x4) and 1536 (3x8). */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define ROTL(x, n) ((n) == 0 ? (x) : (((x) << (n)) | ((x) >> (64 - (n)))))

static const uint64_t RC[12] = {
    0x58, 0x38, 0x3C0, 0xD0, 0x120, 0x14, 0x60, 0x2C, 0x380, 0xF0, 0x1A0, 0x12
};

static void ref_round(uint64_t *A, int n, int c, int r, uint64_t rc,
                      const int *rho_src, const int *rho_rot, int ta, int tb, int seq)
{
    uint64_t T[24], P[8];
    int i, k, g;
    A[0] ^= rc;
    /* chi: 1280 is a snapshot update, 1536 a sequential in-place chain */
    if (seq) {
        for (g = 0; g < c; g++) {
            uint64_t a0 = A[g], a1 = A[g + c], a2 = A[g + 2 * c];
            a0 ^= (~a1) & a2;
            a1 ^= (~a2) & a0;
            a2 ^= (~a0) & a1;
            A[g] = a0; A[g + c] = a1; A[g + 2 * c] = a2;
        }
    } else {
        for (i = 0; i < n; i++) T[i] = A[i];
        for (i = 0; i < n; i++) {
            uint64_t b1 = T[(i + c) % n], b2 = T[(i + 2 * c) % n];
            A[i] = T[i] ^ ((~b1) & b2);
        }
    }
    /* rho */
    for (i = 0; i < n; i++) T[i] = A[i];
    for (i = 0; i < n; i++) A[i] = ROTL(T[rho_src[i]], rho_rot[i]);
    /* theta */
    for (g = 0; g < c; g++) {
        P[g] = 0;
        for (k = 0; k < r; k++) P[g] ^= A[g + k * c];
    }
    for (i = 0; i < n; i++) T[i] = A[i];
    for (i = 0; i < n; i++) {
        uint64_t p = P[(i % c + c - 1) % c];
        T[i] = A[i] ^ ROTL(p, ta) ^ ROTL(p, tb);
    }
    for (i = 0; i < n; i++) A[i] = T[i];
    /* rho */
    for (i = 0; i < n; i++) T[i] = A[i];
    for (i = 0; i < n; i++) A[i] = ROTL(T[rho_src[i]], rho_rot[i]);
}

static const int SRC1280[20] = {0,1,2,3,7,4,5,6,9,10,11,8,12,13,14,15,18,19,16,17};
static const int ROT1280[20] = {0,0,0,0,5,5,5,5,24,24,24,24,1,1,1,1,3,3,3,3};
static const int SRC1536[24] = {0,1,2,3,4,5,6,7,13,14,15,8,9,10,11,12,19,20,21,22,23,16,17,18};
static const int ROT1536[24] = {0,0,0,0,0,0,0,0,3,3,3,3,3,3,3,3,0,0,0,0,0,0,0,0};

static void ref_perm(uint64_t *A, int bits, unsigned nr)
{
    int n = bits == 1280 ? 20 : 24, c = bits == 1280 ? 4 : 8, r = bits == 1280 ? 5 : 3;
    const int *src = bits == 1280 ? SRC1280 : SRC1536;
    const int *rot = bits == 1280 ? ROT1280 : ROT1536;
    int ta = bits == 1280 ? 5 : 20, tb = bits == 1280 ? 14 : 56;
    unsigned i;
    if (nr > 12) nr = 12;
    for (i = 12 - nr; i < 12; i++)
        ref_round(A, n, c, r, RC[i], src, rot, ta, tb, bits == 1536);
}

extern void pqf_zud1280(void *, unsigned);
extern void pqf_zud1536(void *, unsigned);

static uint64_t rs = 0x6a09e667f3bcc908ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(void)
{
    int fail = 0, t, bits;
    unsigned nr;
    for (bits = 1280; bits <= 1536; bits += 256) {
        int n = bits == 1280 ? 20 : 24;
        void (*fn)(void *, unsigned) = bits == 1280 ? pqf_zud1280 : pqf_zud1536;
        for (t = 0; t < 300; t++) {
            for (nr = 0; nr <= 14; nr++) {
                uint64_t a[24], b[24];
                int i;
                for (i = 0; i < n; i++) a[i] = b[i] = rnd();
                ref_perm(a, bits, nr);
                fn(b, nr);
                if (memcmp(a, b, n * 8)) {
                    printf("FAIL bits=%d nr=%u trial=%d\n", bits, nr, t);
                    if (++fail > 6) goto done;
                    break;
                }
            }
        }
    }
done:
    printf(fail ? "ZUD ORACLE FAILURES: %d\n" : "ZUD ORACLE OK (1280+1536, nr 0..14, 300 states each)\n", fail);
    return fail ? 1 : 0;
}
