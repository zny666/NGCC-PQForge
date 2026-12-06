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

/* Returns the upper 64 bits of the 128-bit unsigned product a*b. */
static uint64_t u64_mulhi(uint64_t a, uint64_t b)
{
    uint32_t a0 = (uint32_t) a;
    uint32_t a1 = (uint32_t) (a >> 32);
    uint32_t b0 = (uint32_t) b;
    uint32_t b1 = (uint32_t) (b >> 32);
    uint64_t p00 = (uint64_t) a0 * b0;
    uint64_t p01 = (uint64_t) a0 * b1;
    uint64_t p10 = (uint64_t) a1 * b0;
    uint64_t p11 = (uint64_t) a1 * b1;
    uint64_t mid  = (p00 >> 32) + (uint32_t)p01 + (uint32_t)p10;
    return p11 + (p01 >> 32) + (p10 >> 32) + (mid >> 32);
}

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

/* r = a mod p  (a has 512 bits: a[0..7] are 8 little-endian 64-bit limbs) */
static void reduce512(u256 *r, const uint64_t a[8])
{
    static const uint64_t c = 36113ULL;

    /* Step 1: hi_c = a_hi * c  (a_hi = a[4..7], c < 2^16) */
    uint64_t hi_c[5]; /* hi_c[4] < c since u64_mulhi(2^64-1, c) < c < 2^16 */
    {
        uint64_t carry = 0;
        int i;
        for (i = 0; i < 4; i++) {
            uint64_t lo = a[4 + i] * c;
            uint64_t hi = u64_mulhi(a[4 + i], c);
            uint64_t s  = lo + carry;
            uint64_t c0 = (s < lo) ? 1 : 0;
            hi_c[i] = s;
            carry   = hi + c0;
        }
        hi_c[4] = carry;
    }

    /* Step 2: t = a_lo + hi_c */
    uint64_t t[5]; /* t[4] < c + 1 */
    {
        uint64_t carry = 0;
        int i;
        for (i = 0; i < 4; i++) {
            uint64_t s  = a[i] + hi_c[i];
            uint64_t c0 = (s < a[i]) ? 1 : 0;
            s  += carry;
            uint64_t c1 = (s < carry) ? 1 : 0;
            t[i]  = s;
            carry = c0 + c1;
        }
        t[4] = hi_c[4] + carry; /* tiny: <= c */
    }

    /* Step 3: t[4] * 2^256 ≡ t[4] * c (mod p).  t[4]*c < c^2 < 2^32. */
    {
        uint64_t extra = t[4] * c; /* t[4] < c < 2^16, c < 2^16: product < 2^32 */
        uint64_t carry;
        r->w[0] = t[0] + extra;
        carry   = (r->w[0] < t[0]) ? 1 : 0;
        r->w[1] = t[1] + carry;
        carry   = (r->w[1] < t[1]) ? 1 : 0;
        r->w[2] = t[2] + carry;
        carry   = (r->w[2] < t[2]) ? 1 : 0;
        r->w[3] = t[3] + carry;
        carry   = (r->w[3] < t[3]) ? 1 : 0;
        if (carry) {
            r->w[0] += (uint64_t)c;
        }
    }

    /* Step 4: at most one conditional subtraction to bring below p */
    if (u256_gte(r, &P)) {
        u256_sub(r, r, &P);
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

/* r = (a * b) mod p */
extern void pqf_champ_mul1024(u256 *, const u256 *, const u256 *);
#define mulmod pqf_champ_mul1024

/* 2x2 matrix multiplication over F_p */
static void mat2x2_mul(u256 r[4], const u256 x[4], const u256 y[4])
{
    u256 t0, t1;
    mulmod(&t0, &x[0], &y[0]); mulmod(&t1, &x[2], &y[1]); addmod(&r[0], &t0, &t1);
    mulmod(&t0, &x[1], &y[0]); mulmod(&t1, &x[3], &y[1]); addmod(&r[1], &t0, &t1);
    mulmod(&t0, &x[0], &y[2]); mulmod(&t1, &x[2], &y[3]); addmod(&r[2], &t0, &t1);
    mulmod(&t0, &x[1], &y[2]); mulmod(&t1, &x[3], &y[3]); addmod(&r[3], &t0, &t1);
}

/* Modular inverse: r = a^(p-2) mod p  (Fermat's little theorem, p prime). */
static void invmod(u256 *r, const u256 *a) {
            u256 powers[9], z;
            powers[0] = *a;
            for (unsigned k=1;k<=7;k++) {
                z=powers[k-1];
                for (unsigned j=0;j<(1U<<(k-1));j++) mulmod(&z,&z,&z);
                mulmod(&powers[k],&z,&powers[k-1]);
            }
            unsigned used=0;
            for (int k=7;k>=0;k--) if (240U & (1U<<k)) {
                if (!used) { z=powers[k]; used=1; }
                else {
                    for (unsigned j=0;j<(1U<<k);j++) mulmod(&z,&z,&z);
                    mulmod(&z,&z,&powers[k]);
                }
            }
            for (int k=15;k>=0;k--) {
                mulmod(&z,&z,&z);
                if (29421U & (1U<<k)) mulmod(&z,&z,a);
            }
            *r=z;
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


/* A twelve-bit window table reduces three byte products to two products. */
static Mat2x2 window12_table[4096];
static int window12_ready = 0;

static void build_window12_table(void)
{
    if (window12_ready) return;
    build_byte_table();
    Mat2x2 nibble[16];
    for (unsigned i = 0; i < 16; ++i) {
        Mat2x2 acc;
        memcpy(acc.m, MAT_IDENTITY, sizeof(acc.m));
        for (int bit = 3; bit >= 0; --bit) {
            Mat2x2 tmp;
            mat2x2_mul(tmp.m, acc.m, (i & (1u << bit)) ? GEN_B : GEN_A);
            acc = tmp;
        }
        nibble[i] = acc;
    }
    for (unsigned i = 0; i < 4096; ++i)
        mat2x2_mul(window12_table[i].m, byte_table[i >> 4].m, nibble[i & 15].m);
    window12_ready = 1;
}

/* -------------------------------------------------------------------------
 * public API
 * ------------------------------------------------------------------------- */
static void batch_inverse(u256 output[4], const u256 input[4]) {
            u256 prefix[4], acc={{1}}, inverse;
            for (unsigned i=0;i<4;i++) {
                prefix[i]=acc;
                if (!u256_is_zero(&input[i])) mulmod(&acc,&acc,&input[i]);
            }
            invmod(&inverse,&acc);
            for (int i=3;i>=0;i--) {
                if (u256_is_zero(&input[i])) memset(&output[i],0,sizeof(output[i]));
                else {
                    mulmod(&output[i],&inverse,&prefix[i]);
                    mulmod(&inverse,&inverse,&input[i]);
                }
            }
        }
        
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

    build_window12_table();

    full_bytes = msg_len_bits >> 3;
    i = 0;
    if (full_bytes >= 3) {
        const unsigned left = ((unsigned)msg[0] << 4) | (msg[1] >> 4);
        const unsigned right = ((unsigned)(msg[1] & 15) << 8) | msg[2];
        memcpy(state, window12_table[left].m, sizeof(state));
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, window12_table[right].m);
        memcpy(state, tmp.m, sizeof(state));
        i = 3;
    } else if (full_bytes) {
        memcpy(state, byte_table[(unsigned char)msg[0]].m, sizeof(state));
        i = 1;
    } else {
        memcpy(state, MAT_IDENTITY, sizeof(state));
    }
    for (; full_bytes - i >= 3; i += 3) {
        const unsigned left = ((unsigned)msg[i] << 4) | (msg[i+1] >> 4);
        const unsigned right = ((unsigned)(msg[i+1] & 15) << 8) | msg[i+2];
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, window12_table[left].m);
        mat2x2_mul(state, tmp.m, window12_table[right].m);
    }
    for (; i < full_bytes; ++i) {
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
    u256 inverses[4];
    batch_inverse(inverses,state);
    u1=inverses[0]; u2=inverses[1]; u3=inverses[2]; u4=inverses[3];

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
