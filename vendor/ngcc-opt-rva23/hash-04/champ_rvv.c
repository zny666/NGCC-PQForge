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

/* Binary extended Euclid helpers (256-bit). Public hash inputs -> variable-time
 * inversion is acceptable and far cheaper than constant-time Fermat. */
static void shr1(u256 *x){
    x->w[0] = (x->w[0] >> 1) | (x->w[1] << 63);
    x->w[1] = (x->w[1] >> 1) | (x->w[2] << 63);
    x->w[2] = (x->w[2] >> 1) | (x->w[3] << 63);
    x->w[3] >>= 1;
}
static int is_one(const u256 *x){ return x->w[0] == 1 && (x->w[1] | x->w[2] | x->w[3]) == 0; }
static void half_mod(u256 *x){
    if (x->w[0] & 1){ uint64_t c = u256_add(x, x, &P); shr1(x); if (c) x->w[3] |= 1ULL << 63; }
    else shr1(x);
}
static void sub_mod(u256 *r, const u256 *a, const u256 *b){
    if (u256_gte(a, b)) u256_sub(r, a, b);
    else { u256 pb; u256_sub(&pb, &P, b); u256_add(r, a, &pb); }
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

/* Modular inverse via binary extended Euclid (variable-time; public hash
 * inputs). ~512 shift/subtract iterations on 4 limbs vs ~300 full mulmods
 * for Fermat — inversion dominates CHAMP-1024 (~82%), so this is the big win. */
static void invmod(u256 *r, const u256 *a)
{
    u256 u = *a, v = P, x1 = {{1,0,0,0}}, x2 = {{0,0,0,0}};
    if (u256_is_zero(&u)) { *r = (u256){{0,0,0,0}}; return; }
    while (!is_one(&u) && !is_one(&v)) {
        while (!(u.w[0] & 1)) { shr1(&u); half_mod(&x1); }
        while (!(v.w[0] & 1)) { shr1(&v); half_mod(&x2); }
        if (u256_gte(&u, &v)) { u256_sub(&u, &u, &v); sub_mod(&x1, &x1, &x2); }
        else { u256_sub(&v, &v, &u); sub_mod(&x2, &x2, &x1); }
    }
    *r = is_one(&u) ? x1 : x2;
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
