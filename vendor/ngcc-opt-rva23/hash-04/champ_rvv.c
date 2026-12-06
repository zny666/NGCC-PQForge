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
* CHAMP-1024 (NGCC ICCS submission)
*
* Hash function based on walks in the Cayley graph of GL(2, F_p) where
*     p = 2^256 - 36113  (a 256-bit safe prime; p-1 = 2q, q prime)
* and generator matrices
*     A = [[-2, 1], [4, -3]]
*     B = [[-5, 2], [-6, 2]]  (entries reduced mod p)
* 
* Each input BIT is mapped to a matrix (0 -> A, 1 -> B), MSB-first within 
* a byte. The product of these matrices is accumulated modulo p, and the 
* final result is obtained by inverting and concatenating its entries.
*/

#include <stdint.h>
#include <string.h>
#include "CryptHash_AlgorithmInstance.h"

/* 256-bit integer type: stored as 4 little-endian 64-bit limbs. */
typedef struct { uint64_t w[4]; } u256;
extern void pqf_champ_mulmod256(uint64_t r[4], const uint64_t a[4], const uint64_t b[4]);

/* p = 2^256 - 36113. */
static const u256 P = {{
    0xFFFFFFFFFFFF72EFULL,
    0xFFFFFFFFFFFFFFFFULL,
    0xFFFFFFFFFFFFFFFFULL,
    0xFFFFFFFFFFFFFFFFULL
}};

/* Generators (mod p) stored in column-major order */
static const u256 GEN_A[4] = {
        {{0xFFFFFFFFFFFF72EDULL, 0xFFFFFFFFFFFFFFFFULL,
            0xFFFFFFFFFFFFFFFFULL, 0xFFFFFFFFFFFFFFFFULL}},
        {{4,0,0,0}},
        {{1,0,0,0}},
        {{0xFFFFFFFFFFFF72ECULL, 0xFFFFFFFFFFFFFFFFULL,
            0xFFFFFFFFFFFFFFFFULL, 0xFFFFFFFFFFFFFFFFULL}}
};
static const u256 GEN_B[4] = {
        {{0xFFFFFFFFFFFF72EAULL, 0xFFFFFFFFFFFFFFFFULL,
      0xFFFFFFFFFFFFFFFFULL, 0xFFFFFFFFFFFFFFFFULL}},
        {{0xFFFFFFFFFFFF72E9ULL, 0xFFFFFFFFFFFFFFFFULL,
            0xFFFFFFFFFFFFFFFFULL, 0xFFFFFFFFFFFFFFFFULL}},
        {{2,0,0,0}},
        {{2,0,0,0}}
};

/* Identity matrix in column-major order (1, 0, 0, 1). */
static const u256 MAT_IDENTITY[4] = {
        {{1,0,0,0}}, {{0,0,0,0}}, {{0,0,0,0}}, {{1,0,0,0}}
};

/* -------------------------------------------------------------------------
 * Basic 256-bit arithmetic helpers
 * ------------------------------------------------------------------------- */

/* Returns 1 if a >= b (unsigned). */
static int u256_gte(const u256 *a, const u256 *b)
{
    int i;
    for (i = 3; i >= 0; i--) {
        if (a->w[i] > b->w[i]) return 1;
        if (a->w[i] < b->w[i]) return 0;
    }
    return 1;
}

/* Returns 1 if a == 0. */
static int u256_is_zero(const u256 *a)
{
    return (a->w[0] | a->w[1] | a->w[2] | a->w[3]) == 0;
}

/* r = a + b.  Returns the carry bit (0 or 1). */
static uint64_t u256_add(u256 *r, const u256 *a, const u256 *b)
{
    uint64_t carry = 0;
    int i;
    for (i = 0; i < 4; i++) {
        uint64_t s  = a->w[i] + b->w[i];
        uint64_t c0 = (s < a->w[i]) ? 1 : 0;
        s  += carry;
        uint64_t c1 = (s < carry) ? 1 : 0;
        r->w[i] = s;
        carry = c0 + c1;
    }
    return carry;
}

/* r = a - b (assumes a >= b). */
static void u256_sub(u256 *r, const u256 *a, const u256 *b)
{
    uint64_t borrow = 0;
    int i;
    for (i = 0; i < 4; i++) {
        uint64_t t  = a->w[i] - borrow;
        uint64_t b0 = (a->w[i] < borrow) ? 1 : 0;
        uint64_t t2 = t - b->w[i];
        uint64_t b1 = (t < b->w[i]) ? 1 : 0;
        r->w[i] = t2;
        borrow  = b0 + b1;
    }
}

/* r = (a + b) mod p */
static void addmod(u256 *r, const u256 *a, const u256 *b)
{
    uint64_t carry = u256_add(r, a, b);
    if (carry || u256_gte(r, &P)) {
        u256_sub(r, r, &P);
    }
}

/* r = (a * b) mod p — fused schoolbook + reduction in asm/champ.S (register-only). */
static void mulmod(u256 *r, const u256 *a, const u256 *b)
{
    pqf_champ_mulmod256(r->w, a->w, b->w);
}

/* r = a^(2^n) by n repeated squarings. */
static void sqn(u256 *r, const u256 *a, int n)
{
    u256 t = *a;
    int i;
    for (i = 0; i < n; i++) mulmod(&t, &t, &t);
    *r = t;
}

/* 2x2 matrix multiplication over F_p */
static void mat2x2_mul(u256 r[4], const u256 x[4], const u256 y[4])
{
    u256 t0, t1;
    mulmod(&t0, &x[0], &y[0]); mulmod(&t1, &x[2], &y[1]); addmod(&r[0], &t0, &t1);
    mulmod(&t0, &x[1], &y[0]); mulmod(&t1, &x[3], &y[1]); addmod(&r[1], &t0, &t1);
    mulmod(&t0, &x[0], &y[2]); mulmod(&t1, &x[2], &y[3]); addmod(&r[2], &t0, &t1);
    mulmod(&t0, &x[1], &y[2]); mulmod(&t1, &x[3], &y[3]); addmod(&r[3], &t0, &t1);
}

/* Modular inverse: r = a^(p-2) mod p, p-2 = (2^240-1)*2^16 + 0x72ED.
 * Addition chain: B = a^(2^240-1) from b16 = a^(2^16-1) plus 14 increments
 * of (B^2^16 * b16); then r = B^(2^16) * a^0x72ED. ~300 mulmod vs 458 for
 * LSB-first square-and-multiply over the 256-bit exponent. */
static void invmod(u256 *r, const u256 *a)
{
    u256 t, b2, b4, b8, b16, B, res, ap, acc;
    uint64_t L = 0x72EDULL;
    int i;

    /* b16 = a^(2^16-1): chain 1->2->4->8->16 (15 squarings, 4 muls). */
    mulmod(&t, a, a);            /* a^2 */
    mulmod(&b2, &t, a);          /* a^3 */
    sqn(&t, &b2, 2);  mulmod(&b4, &t, &b2);    /* a^15 */
    sqn(&t, &b4, 4);  mulmod(&b8, &t, &b4);    /* a^255 */
    sqn(&t, &b8, 8);  mulmod(&b16, &t, &b8);   /* a^65535 */

    /* B = a^(2^240-1): 240 = 16*15, append 14 more 16-bit one-runs. */
    B = b16;
    for (i = 0; i < 14; i++) { sqn(&t, &B, 16); mulmod(&B, &t, &b16); }

    /* res = B^(2^16) * a^L */
    sqn(&res, &B, 16);
    ap = *a;
    acc = (u256){{1,0,0,0}};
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
typedef struct { u256 m[4]; } Mat2x2;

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
    u256 state[4];
    u256 u1, u2, u3, u4;
    const u256 *out[4];
    int ci, limb;

    (void)digest_len_bits; /* fixed at 1024 bits for this instance */

    build_byte_table();

    memcpy(state, MAT_IDENTITY, sizeof(state));

    full_bytes = msg_len_bits >> 3;
    for (i = 0; i < full_bytes; i++) {
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, byte_table[(unsigned char)msg[i]].m);
        memcpy(state, tmp.m, sizeof(state));
    }

    /* Handle remaining partial byte bits, MSB first */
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

    /*
     * Digest construction (1024 bits = 4 x 256 bits, little-endian):
     */
    if (u256_is_zero(&state[0])) memset(&u1, 0, sizeof(u1)); else invmod(&u1, &state[0]);
    if (u256_is_zero(&state[1])) memset(&u2, 0, sizeof(u2)); else invmod(&u2, &state[1]);
    if (u256_is_zero(&state[2])) memset(&u3, 0, sizeof(u3)); else invmod(&u3, &state[2]);
    if (u256_is_zero(&state[3])) memset(&u4, 0, sizeof(u4)); else invmod(&u4, &state[3]);

    out[0] = &u1;
        out[1] = &u2;
        out[2] = &u3;
    out[3] = &u4;

    for (ci = 0; ci < 4; ci++) {
        for (limb = 0; limb < 4; limb++) {
            uint64_t val = out[ci]->w[limb];
            digest[ci * 32 + limb * 8 + 0] = (unsigned char)(val);
            digest[ci * 32 + limb * 8 + 1] = (unsigned char)(val >>  8);
            digest[ci * 32 + limb * 8 + 2] = (unsigned char)(val >> 16);
            digest[ci * 32 + limb * 8 + 3] = (unsigned char)(val >> 24);
            digest[ci * 32 + limb * 8 + 4] = (unsigned char)(val >> 32);
            digest[ci * 32 + limb * 8 + 5] = (unsigned char)(val >> 40);
            digest[ci * 32 + limb * 8 + 6] = (unsigned char)(val >> 48);
            digest[ci * 32 + limb * 8 + 7] = (unsigned char)(val >> 56);
        }
    }

    return 0;
}
