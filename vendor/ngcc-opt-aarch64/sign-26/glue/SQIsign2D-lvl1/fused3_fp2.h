#ifndef PQF_FUSED3_FP2_H
#define PQF_FUSED3_FP2_H
#include <fp2.h>
static inline __attribute__((always_inline)) void
pqf_three_wide(uint64_t *t, const fp_t *a, const fp_t *b)
{
    uint64_t u0 = 0, u1 = 0, u2 = 0;
    unsigned __int128 z, s;
    z = (unsigned __int128)(*a)[0] * (*b)[0];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[0] = u0; u0 = u1; u1 = u2; u2 = 0;
    z = (unsigned __int128)(*a)[0] * (*b)[1];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[1] * (*b)[0];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[1] = u0; u0 = u1; u1 = u2; u2 = 0;
    z = (unsigned __int128)(*a)[0] * (*b)[2];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[1] * (*b)[1];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[2] * (*b)[0];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[2] = u0; u0 = u1; u1 = u2; u2 = 0;
    z = (unsigned __int128)(*a)[0] * (*b)[3];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[1] * (*b)[2];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[2] * (*b)[1];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[3] * (*b)[0];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[3] = u0; u0 = u1; u1 = u2; u2 = 0;
    z = (unsigned __int128)(*a)[1] * (*b)[3];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[2] * (*b)[2];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[3] * (*b)[1];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[4] = u0; u0 = u1; u1 = u2; u2 = 0;
    z = (unsigned __int128)(*a)[2] * (*b)[3];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    z = (unsigned __int128)(*a)[3] * (*b)[2];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[5] = u0; u0 = u1; u1 = u2; u2 = 0;
    z = (unsigned __int128)(*a)[3] * (*b)[3];
    s = (unsigned __int128)u0 + (uint64_t)z;
    u0 = (uint64_t)s;
    s = (unsigned __int128)u1 + (uint64_t)(z >> 64) + (s >> 64);
    u1 = (uint64_t)s; u2 += (uint64_t)(s >> 64);
    t[6] = u0; u0 = u1; u1 = u2; u2 = 0;
    t[7] = u0; t[8] = 0;
}
static inline __attribute__((always_inline)) void
pqf_three_sub(uint64_t *t, const uint64_t *a)
{
    uint64_t borrow = 0;
    unsigned __int128 v;
    v = (unsigned __int128)t[0] - a[0] - borrow;
    t[0] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[1] - a[1] - borrow;
    t[1] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[2] - a[2] - borrow;
    t[2] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[3] - a[3] - borrow;
    t[3] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[4] - a[4] - borrow;
    t[4] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[5] - a[5] - borrow;
    t[5] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[6] - a[6] - borrow;
    t[6] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[7] - a[7] - borrow;
    t[7] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
    v = (unsigned __int128)t[8] - a[8] - borrow;
    t[8] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
}
static inline __attribute__((always_inline)) void
pqf_three_add_pr(uint64_t *t)
{
    uint64_t carry = 0;
    unsigned __int128 v;
    v = (unsigned __int128)t[4] + UINT64_C(0xffffffffffffffff) + carry;
    t[4] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[5] + UINT64_C(0xffffffffffffffff) + carry;
    t[5] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[6] + UINT64_C(0xa7ecc14ec3fa83c7) + carry;
    t[6] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[7] + UINT64_C(0x62d7f37f9815e5fc) + carry;
    t[7] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[8] + UINT64_C(0x0000000000000000) + carry;
    t[8] = (uint64_t)v; carry = (uint64_t)(v >> 64);
}
static inline __attribute__((always_inline)) void
pqf_three_redc(fp_t *out, uint64_t *t, unsigned corrections)
{
    uint64_t m, carry;
    unsigned __int128 v;
    /* p[0]=-1: each low limb cancels, then add m*(p+1). */
    m = t[0]; carry = 0;
    v = (unsigned __int128)m * UINT64_C(0xa7ecc14ec3fa83c8) + t[2] + carry;
    t[2] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)m * UINT64_C(0x62d7f37f9815e5fc) + t[3] + carry;
    t[3] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[4] + carry;
    t[4] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[5] + carry;
    t[5] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[6] + carry;
    t[6] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[7] + carry;
    t[7] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[8] + carry;
    t[8] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    m = t[1]; carry = 0;
    v = (unsigned __int128)m * UINT64_C(0xa7ecc14ec3fa83c8) + t[3] + carry;
    t[3] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)m * UINT64_C(0x62d7f37f9815e5fc) + t[4] + carry;
    t[4] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[5] + carry;
    t[5] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[6] + carry;
    t[6] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[7] + carry;
    t[7] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[8] + carry;
    t[8] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    m = t[2]; carry = 0;
    v = (unsigned __int128)m * UINT64_C(0xa7ecc14ec3fa83c8) + t[4] + carry;
    t[4] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)m * UINT64_C(0x62d7f37f9815e5fc) + t[5] + carry;
    t[5] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[6] + carry;
    t[6] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[7] + carry;
    t[7] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[8] + carry;
    t[8] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    m = t[3]; carry = 0;
    v = (unsigned __int128)m * UINT64_C(0xa7ecc14ec3fa83c8) + t[5] + carry;
    t[5] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)m * UINT64_C(0x62d7f37f9815e5fc) + t[6] + carry;
    t[6] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[7] + carry;
    t[7] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)t[8] + carry;
    t[8] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    /* T<2*p*R gives U<3*p; retain the high limb until canonical. */
    for (unsigned step = 0; step < corrections; ++step) {
        uint64_t d[5], borrow = 0;
        v = (unsigned __int128)t[4] - UINT64_C(0xffffffffffffffff) - borrow;
        d[0] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
        v = (unsigned __int128)t[5] - UINT64_C(0xffffffffffffffff) - borrow;
        d[1] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
        v = (unsigned __int128)t[6] - UINT64_C(0xa7ecc14ec3fa83c7) - borrow;
        d[2] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
        v = (unsigned __int128)t[7] - UINT64_C(0x62d7f37f9815e5fc) - borrow;
        d[3] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
        v = (unsigned __int128)t[8] - UINT64_C(0x0000000000000000) - borrow;
        d[4] = (uint64_t)v; borrow = (uint64_t)(v >> 64) & 1;
        uint64_t mask = UINT64_C(0) - (borrow ^ 1);
        t[4] = (d[0] & mask) | (t[4] & ~mask);
        t[5] = (d[1] & mask) | (t[5] & ~mask);
        t[6] = (d[2] & mask) | (t[6] & ~mask);
        t[7] = (d[3] & mask) | (t[7] & ~mask);
        t[8] = (d[4] & mask) | (t[8] & ~mask);
    }
    (*out)[0] = t[4];
    (*out)[1] = t[5];
    (*out)[2] = t[6];
    (*out)[3] = t[7];
}
static inline __attribute__((always_inline)) void
pqf_three_product(fp2_t *out, const fp2_t *a, const fp2_t *b)
{
    uint64_t ac[9], bd[9], st[9];
    fp_t s, t;
    unsigned __int128 v;
    uint64_t carry = 0;
    carry = 0;
    v = (unsigned __int128)a->re[0] + a->im[0] + carry;
    s[0] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)a->re[1] + a->im[1] + carry;
    s[1] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)a->re[2] + a->im[2] + carry;
    s[2] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)a->re[3] + a->im[3] + carry;
    s[3] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    carry = 0;
    v = (unsigned __int128)b->re[0] + b->im[0] + carry;
    t[0] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)b->re[1] + b->im[1] + carry;
    t[1] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)b->re[2] + b->im[2] + carry;
    t[2] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    v = (unsigned __int128)b->re[3] + b->im[3] + carry;
    t[3] = (uint64_t)v; carry = (uint64_t)(v >> 64);
    pqf_three_wide(ac, &a->re, &b->re);
    pqf_three_wide(bd, &a->im, &b->im);
    pqf_three_wide(st, &s, &t);
    pqf_three_sub(st, ac);
    pqf_three_sub(st, bd);
    pqf_three_add_pr(ac);
    pqf_three_sub(ac, bd);
    /* All inputs are consumed before either output is stored. */
    pqf_three_redc(&out->re, ac, 2);
    pqf_three_redc(&out->im, st, 1);
}
#endif
