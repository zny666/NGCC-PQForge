/*
The software is provided by the Institute of Commercial Cryptography Standards
(ICCS), and is used for algorithm submissions in the Next-generation Commercial
Cryptographic Algorithms Program (NGCC).

ICCS doesn't represent or warrant that the operation of the software will be
uninterrupted or error-free in all cases. ICCS will take no responsibility for
the use of the software or the results thereof, if the software is used for any
other purposes.
*/

/*
* CHAMP-512 (NGCC ICCS submission) — RVA23 assembly overlay.
*
* Hash based on walks in the Cayley graph of GL(2, F_p), p = 2^128 - 15449.
* mulmod is a fused register-only 2x2 schoolbook + pseudo-Mersenne fold
* (asm/champ.S). invmod uses an addition chain for p-2 = (2^112-1)*2^16 + 0xC3A5.
*/

#include <stdint.h>
#include <string.h>
#include "CryptHash_AlgorithmInstance.h"

/* 128-bit integer type: stored as 2 little-endian 64-bit limbs.   */
typedef struct { uint64_t w[2]; } u128;
extern void pqf_champ_mulmod128(uint64_t r[2], const uint64_t a[2], const uint64_t b[2]);

/* p = 2^128 - 15449.  15449 = 0x3C59, so low limb = 2^64 - 15449. */
static const u128 P = {{ 0xFFFFFFFFFFFFC3A7ULL, 0xFFFFFFFFFFFFFFFFULL }};

/* Generators (mod p) stored column-major: (m00, m10, m01, m11)    */
static const u128 GEN_A[4] = {
    {{0xFFFFFFFFFFFFC3A5ULL, 0xFFFFFFFFFFFFFFFFULL}}, {{4,0}}, {{1,0}}, {{0xFFFFFFFFFFFFC3A4ULL, 0xFFFFFFFFFFFFFFFFULL}}
};
static const u128 GEN_B[4] = {
    {{0xFFFFFFFFFFFFC3A2ULL, 0xFFFFFFFFFFFFFFFFULL}},
    {{0xFFFFFFFFFFFFC3A1ULL, 0xFFFFFFFFFFFFFFFFULL}},
    {{2, 0}},
    {{2, 0}}
};

/* Identity matrix col-major (1, 0, 0, 1) */
static const u128 MAT_IDENTITY[4] = {
    {{1,0}}, {{0,0}}, {{0,0}}, {{1,0}}
};

/* -------------------------------------------------------------------------
 * 128-bit arithmetic helpers
 * ------------------------------------------------------------------------- */

static int u128_gte(const u128 *a, const u128 *b)
{
    if (a->w[1] != b->w[1]) return a->w[1] > b->w[1];
    return a->w[0] >= b->w[0];
}

static int u128_is_zero(const u128 *a)
{
    return (a->w[0] | a->w[1]) == 0;
}

static uint64_t u128_add(u128 *r, const u128 *a, const u128 *b)
{
    uint64_t s0 = a->w[0] + b->w[0];
    uint64_t c0 = (s0 < a->w[0]) ? 1 : 0;
    r->w[0] = s0;
    uint64_t s1 = a->w[1] + b->w[1];
    uint64_t c1 = (s1 < a->w[1]) ? 1 : 0;
    s1 += c0;
    uint64_t c2 = (s1 < c0) ? 1 : 0;
    r->w[1] = s1;
    return c1 + c2;
}

static void u128_sub(u128 *r, const u128 *a, const u128 *b)
{
    uint64_t a0 = a->w[0];
    uint64_t a1 = a->w[1];
    uint64_t w0 = a0 - b->w[0];
    uint64_t borrow = (a0 < b->w[0]) ? 1 : 0;
    r->w[0] = w0;
    r->w[1] = a1 - b->w[1] - borrow;
}

/* r = (a + b) mod p */
static void addmod(u128 *r, const u128 *a, const u128 *b)
{
    uint64_t carry = u128_add(r, a, b);
    if (carry || u128_gte(r, &P)) {
        u128_sub(r, r, &P);
    }
}

/* r = (a * b) mod p — fused schoolbook + reduction in asm/champ.S. */
static void mulmod(u128 *r, const u128 *a, const u128 *b)
{
    pqf_champ_mulmod128(r->w, a->w, b->w);
}

/* r = a^(2^n) by n repeated squarings. */
static void sqn(u128 *r, const u128 *a, int n)
{
    u128 t = *a;
    int i;
    for (i = 0; i < n; i++) mulmod(&t, &t, &t);
    *r = t;
}

/* 2x2 matrix multiplication over F_p  */
static void mat2x2_mul(u128 r[4], const u128 x[4], const u128 y[4])
{
    u128 t0, t1;
    mulmod(&t0, &x[0], &y[0]); mulmod(&t1, &x[2], &y[1]); addmod(&r[0], &t0, &t1);
    mulmod(&t0, &x[1], &y[0]); mulmod(&t1, &x[3], &y[1]); addmod(&r[1], &t0, &t1);
    mulmod(&t0, &x[0], &y[2]); mulmod(&t1, &x[2], &y[3]); addmod(&r[2], &t0, &t1);
    mulmod(&t0, &x[1], &y[2]); mulmod(&t1, &x[3], &y[3]); addmod(&r[3], &t0, &t1);
}

/* Modular inverse: r = a^(p-2) mod p, p-2 = (2^112-1)*2^16 + 0xC3A5.
 * B = a^(2^112-1) from b16 = a^(2^16-1) plus 6 increments of (B^2^16 * b16);
 * then r = B^(2^16) * a^0xC3A5. ~162 mulmod vs 248 for LSB-first. */
static void invmod(u128 *r, const u128 *a)
{
    u128 t, b2, b4, b8, b16, B, res, ap, acc;
    uint64_t L = 0xC3A5ULL;
    int i;

    mulmod(&t, a, a);            /* a^2 */
    mulmod(&b2, &t, a);          /* a^3 */
    sqn(&t, &b2, 2);  mulmod(&b4, &t, &b2);    /* a^15 */
    sqn(&t, &b4, 4);  mulmod(&b8, &t, &b4);    /* a^255 */
    sqn(&t, &b8, 8);  mulmod(&b16, &t, &b8);   /* a^65535 */

    B = b16;
    for (i = 0; i < 6; i++) { sqn(&t, &B, 16); mulmod(&B, &t, &b16); }

    sqn(&res, &B, 16);
    ap = *a;
    acc = (u128){{1,0}};
    for (i = 0; i < 16; i++) {
        if (L & 1ULL) mulmod(&acc, &acc, &ap);
        mulmod(&ap, &ap, &ap);
        L >>= 1;
    }
    mulmod(r, &res, &acc);
}

/* -------------------------------------------------------------------------
 * Byte-table: precomputed 2x2 matrix product for each byte value 0..255.
 * ------------------------------------------------------------------------- */
typedef struct { u128 m[4]; } Mat2x2;

static Mat2x2 byte_table[256];
static int     byte_table_ready = 0;

static void build_byte_table(void)
{
    int i;
    if (byte_table_ready) return;
    for (i = 0; i < 256; i++) {
        Mat2x2 acc;
        int b;
        memcpy(acc.m, MAT_IDENTITY, sizeof(acc.m));
        for (b = 7; b >= 0; b--) {
            int bit = (i >> b) & 1;
            Mat2x2 tmp;
            mat2x2_mul(tmp.m, acc.m, bit ? GEN_B : GEN_A);
            acc = tmp;
        }
        byte_table[i] = acc;
    }
    byte_table_ready = 1;
}

/* -------------------------------------------------------------------------
 * public API
 * ------------------------------------------------------------------------- */
int CryptHash(int digest_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *digest)
{
    unsigned long long full_bytes, i;
    unsigned int remaining_bits;
    u128 state[4];
    u128 u1, u2, u3, u4;
    const u128 *out[4];
    int ci, limb;

    (void)digest_len_bits; /* fixed at 512 bits for this instance */

    build_byte_table();

    memcpy(state, MAT_IDENTITY, sizeof(state));

    full_bytes = msg_len_bits >> 3;
    for (i = 0; i < full_bytes; i++) {
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, byte_table[(unsigned char)msg[i]].m);
        memcpy(state, tmp.m, sizeof(state));
    }

    remaining_bits = (unsigned int)(msg_len_bits & 7u);
    if (remaining_bits > 0) {
        unsigned char byte = msg[full_bytes];
        int b;
        for (b = 7; b >= (int)(8 - remaining_bits); b--) {
            int bit = (byte >> b) & 1;
            Mat2x2 tmp;
            mat2x2_mul(tmp.m, state, bit ? GEN_B : GEN_A);
            memcpy(state, tmp.m, sizeof(state));
        }
    }

    if (u128_is_zero(&state[0])) memset(&u1, 0, sizeof(u1)); else invmod(&u1, &state[0]);
    if (u128_is_zero(&state[1])) memset(&u2, 0, sizeof(u2)); else invmod(&u2, &state[1]);
    if (u128_is_zero(&state[2])) memset(&u3, 0, sizeof(u3)); else invmod(&u3, &state[2]);
    if (u128_is_zero(&state[3])) memset(&u4, 0, sizeof(u4)); else invmod(&u4, &state[3]);

    out[0] = &u1;
    out[1] = &u2;
    out[2] = &u3;
    out[3] = &u4;

    for (ci = 0; ci < 4; ci++) {
        for (limb = 0; limb < 2; limb++) {
            uint64_t val = out[ci]->w[limb];
            digest[ci * 16 + limb * 8 + 0] = (unsigned char)(val);
            digest[ci * 16 + limb * 8 + 1] = (unsigned char)(val >>  8);
            digest[ci * 16 + limb * 8 + 2] = (unsigned char)(val >> 16);
            digest[ci * 16 + limb * 8 + 3] = (unsigned char)(val >> 24);
            digest[ci * 16 + limb * 8 + 4] = (unsigned char)(val >> 32);
            digest[ci * 16 + limb * 8 + 5] = (unsigned char)(val >> 40);
            digest[ci * 16 + limb * 8 + 6] = (unsigned char)(val >> 48);
            digest[ci * 16 + limb * 8 + 7] = (unsigned char)(val >> 56);
        }
    }

    return 0;
}