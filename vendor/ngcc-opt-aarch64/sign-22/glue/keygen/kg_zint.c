#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "kg_zint.h"

static void zi_reserve(zint *z, uint32_t cap) {
    if (z->cap >= cap) return;
    uint32_t nc = z->cap ? z->cap : 8;
    while (nc < cap) nc *= 2;
    z->d = realloc(z->d, (size_t)nc * 4);
    z->cap = nc;
}
static void zi_norm(zint *z) {
    while (z->len && z->d[z->len - 1] == 0) z->len--;
    if (z->len == 0) z->sign = 0;
}

void zi_init(zint *z) { z->sign = 0; z->len = 0; z->cap = 0; z->d = NULL; }
void zi_free(zint *z) { free(z->d); zi_init(z); }

void zi_set_i64(zint *z, int64_t v) {
    uint64_t a;
    if (v == 0) { z->sign = 0; z->len = 0; return; }
    if (v < 0) { z->sign = -1; a = (uint64_t)(-(v + 1)) + 1; }
    else { z->sign = 1; a = (uint64_t)v; }
    zi_reserve(z, 2);
    z->d[0] = (uint32_t)a;
    z->d[1] = (uint32_t)(a >> 32);
    z->len = z->d[1] ? 2 : 1;
}

void zi_copy(zint *r, const zint *a) {
    if (r == a) return;
    zi_reserve(r, a->len);
    memcpy(r->d, a->d, (size_t)a->len * 4);
    r->len = a->len;
    r->sign = a->sign;
}

unsigned zi_bitlen(const zint *z) {
    if (z->len == 0) return 0;
    uint32_t t = z->d[z->len - 1];
    unsigned b = 0;
    while (t) { b++; t >>= 1; }
    return (z->len - 1) * 32 + b;
}

int zi_is_zero(const zint *z) { return z->sign == 0; }

int zi_cmp_abs(const zint *a, const zint *b) {
    if (a->len != b->len) return a->len < b->len ? -1 : 1;
    for (uint32_t i = a->len; i-- > 0;) {
        if (a->d[i] != b->d[i]) return a->d[i] < b->d[i] ? -1 : 1;
    }
    return 0;
}

/* |r| = |a| + |b| */
static void abs_add(zint *r, const zint *a, const zint *b) {
    const zint *x = a, *y = b;
    if (x->len < y->len) { const zint *t = x; x = y; y = t; }
    zi_reserve(r, x->len + 1);
    uint64_t carry = 0;
    uint32_t i;
    for (i = 0; i < y->len; i++) {
        uint64_t s = (uint64_t)x->d[i] + y->d[i] + carry;
        r->d[i] = (uint32_t)s;
        carry = s >> 32;
    }
    for (; i < x->len; i++) {
        uint64_t s = (uint64_t)x->d[i] + carry;
        r->d[i] = (uint32_t)s;
        carry = s >> 32;
    }
    r->d[i] = (uint32_t)carry;
    r->len = x->len + 1;
    zi_norm(r);
}

/* |r| = |a| - |b|, requires |a| >= |b| */
static void abs_sub(zint *r, const zint *a, const zint *b) {
    zi_reserve(r, a->len);
    int64_t borrow = 0;
    uint32_t i;
    for (i = 0; i < a->len; i++) {
        int64_t s = (int64_t)a->d[i] - (i < b->len ? b->d[i] : 0) - borrow;
        if (s < 0) { s += ((int64_t)1 << 32); borrow = 1; } else borrow = 0;
        r->d[i] = (uint32_t)s;
    }
    r->len = a->len;
    zi_norm(r);
}

void zi_add(zint *r, const zint *a, const zint *b) {
    if (a->sign == 0) { zi_copy(r, b); return; }
    if (b->sign == 0) { zi_copy(r, a); return; }
    if (a->sign == b->sign) {
        int s = a->sign;
        abs_add(r, a, b);
        r->sign = r->len ? s : 0;
    } else {
        int c = zi_cmp_abs(a, b);
        if (c == 0) { r->sign = 0; r->len = 0; return; }
        if (c > 0) { int s = a->sign; abs_sub(r, a, b); r->sign = r->len ? s : 0; }
        else       { int s = b->sign; abs_sub(r, b, a); r->sign = r->len ? s : 0; }
    }
}

void zi_sub(zint *r, const zint *a, const zint *b) {
    zint nb = *b;       /* shallow negate trick (b unmodified) */
    nb.sign = -b->sign;
    zi_add(r, a, &nb);
}

void zi_neg(zint *z) { z->sign = -z->sign; }

void zi_mul(zint *r, const zint *a, const zint *b) {
    if (a->sign == 0 || b->sign == 0) { r->sign = 0; r->len = 0; return; }
    uint32_t rl = a->len + b->len;
    uint32_t *tmp = calloc(rl, 4);
    for (uint32_t i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        uint64_t ai = a->d[i];
        for (uint32_t j = 0; j < b->len; j++) {
            uint64_t s = ai * b->d[j] + tmp[i + j] + carry;
            tmp[i + j] = (uint32_t)s;
            carry = s >> 32;
        }
        uint32_t k = i + b->len;
        while (carry) {
            uint64_t s = (uint64_t)tmp[k] + carry;
            tmp[k] = (uint32_t)s;
            carry = s >> 32;
            k++;
        }
    }
    zi_reserve(r, rl);
    memcpy(r->d, tmp, (size_t)rl * 4);
    free(tmp);
    r->len = rl;
    r->sign = a->sign * b->sign;
    zi_norm(r);
}

void zi_addmul_u32(zint *r, const zint *m, uint32_t t) {
    if (t == 0 || m->sign == 0) return;
    zint tmp; zi_init(&tmp);
    zi_reserve(&tmp, m->len + 1);
    uint64_t carry = 0;
    for (uint32_t i = 0; i < m->len; i++) {
        uint64_t s = (uint64_t)m->d[i] * t + carry;
        tmp.d[i] = (uint32_t)s;
        carry = s >> 32;
    }
    tmp.d[m->len] = (uint32_t)carry;
    tmp.len = m->len + 1;
    tmp.sign = m->sign;
    zi_norm(&tmp);
    zi_add(r, r, &tmp);
    zi_free(&tmp);
}

void zi_mul_u32(zint *r, uint32_t t) {
    if (t == 0 || r->sign == 0) { r->sign = 0; r->len = 0; return; }
    zi_reserve(r, r->len + 1);
    uint64_t carry = 0;
    for (uint32_t i = 0; i < r->len; i++) {
        uint64_t s = (uint64_t)r->d[i] * t + carry;
        r->d[i] = (uint32_t)s;
        carry = s >> 32;
    }
    r->d[r->len] = (uint32_t)carry;
    r->len += 1;
    zi_norm(r);
}

/* Barrett reduction of a 64-bit value < 2^63 by a 31-bit prime. */
static inline uint32_t red64(uint64_t x, uint32_t p, uint64_t mu) {
    uint64_t q = (uint64_t)(((unsigned __int128)x * mu) >> 64);
    uint64_t r = x - q * (uint64_t)p;
    if (r >= p) r -= p;
    return (uint32_t)r;
}

uint32_t zi_mod_u32(const zint *z, uint32_t p) {
    static uint32_t cached_p;
    static uint64_t cached_mu;
    if (p != cached_p) { cached_p = p; cached_mu = UINT64_MAX / p; }
    uint64_t mu = cached_mu, r = 0;
    for (uint32_t i = z->len; i-- > 0;)
        r = red64((r << 32) | z->d[i], p, mu);
    if (z->sign < 0 && r != 0) r = p - r;
    return (uint32_t)r;
}

/* Same residue with the Barrett constant supplied by the caller: used by the
 * per-prime conversion loop so the modulus/constant check is hoisted. */
uint32_t zi_mod_u32_mu(const zint *z, uint32_t p, uint64_t mu) {
    uint64_t r = 0;
    switch (z->len) {
    case 0: r = 0; break;
    case 1: r = z->d[0] % p; break;
    case 2: r = red64(((uint64_t)z->d[1] << 32) | z->d[0], p, mu); break;
    case 3:
        r = red64(((uint64_t)z->d[2] << 32) | z->d[1], p, mu);
        r = red64((r << 32) | z->d[0], p, mu);
        break;
    default:
        for (uint32_t i = z->len; i-- > 0;)
            r = red64((r << 32) | z->d[i], p, mu);
        break;
    }
    if (z->sign < 0 && r != 0) r = p - r;
    return (uint32_t)r;
}

/* slow path: build the full shifted zint and subtract */
static void zi_sub_shifted_slow(zint *r, __int128 v, unsigned shiftbits) {
    int neg = v < 0;
    unsigned __int128 a = neg ? (unsigned __int128)(-v) : (unsigned __int128)v;
    unsigned limb = shiftbits / 32, bit = shiftbits % 32;
    unsigned __int128 sh = a << bit;
    zint t; zi_init(&t);
    zi_reserve(&t, limb + 6);
    memset(t.d, 0, (size_t)(limb + 6) * 4);
    for (unsigned i = 0; i < 5; i++) {
        t.d[limb + i] = (uint32_t)(sh & 0xFFFFFFFFu);
        sh >>= 32;
    }
    t.d[limb + 5] = (uint32_t)sh;
    t.len = limb + 6;
    t.sign = neg ? -1 : 1;
    zi_norm(&t);
    zi_sub(r, r, &t);
    zi_free(&t);
}

/* fast in-place: r -= (v << shiftbits). window add is O(6 + carries);
 * window subtract compares magnitudes first and falls back when |r| < |v<<sh|. */
void zi_sub_shifted_i128(zint *r, __int128 v, unsigned shiftbits) {
    if (v == 0) return;
    int vsign = v < 0 ? -1 : 1;
    if (r->sign == 0 || r->sign != vsign) {
        /* magnitude grows: |r| += |v<<sh| with sign = (r->sign != 0 ? r->sign : -vsign) */
        unsigned __int128 a = vsign < 0 ? (unsigned __int128)(-v) : (unsigned __int128)v;
        unsigned limb = shiftbits / 32, bit = shiftbits % 32;
        unsigned __int128 sh = a << bit;
        uint32_t w[6];
        for (unsigned i = 0; i < 6; i++) { w[i] = (uint32_t)sh; sh >>= 32; }
        unsigned need = limb + 7;
        if (r->cap < need + 1) { zi_sub_shifted_slow(r, v, shiftbits); return; }
        if (r->len < need) memset(r->d + r->len, 0, (size_t)(need - r->len) * 4);
        uint64_t carry = 0;
        for (unsigned i = 0; i < 6; i++) {
            uint64_t s2 = (uint64_t)r->d[limb + i] + w[i] + carry;
            r->d[limb + i] = (uint32_t)s2;
            carry = s2 >> 32;
        }
        unsigned k = limb + 6;
        while (carry) {
            uint64_t s2 = (uint64_t)r->d[k] + carry;
            r->d[k] = (uint32_t)s2;
            carry = s2 >> 32;
            k++;
        }
        if (need > r->len) r->len = need;
        if (r->sign == 0) r->sign = -vsign;
        zi_norm(r);
        return;
    }
    /* same sign: magnitude shrinks if |r| >= |v<<sh| */
    unsigned __int128 a = vsign < 0 ? (unsigned __int128)(-v) : (unsigned __int128)v;
    unsigned limb = shiftbits / 32, bit = shiftbits % 32;
    unsigned __int128 sh = a << bit;
    uint32_t w[6];
    for (unsigned i = 0; i < 6; i++) { w[i] = (uint32_t)sh; sh >>= 32; }
    /* compare |r| vs window<<32*limb */
    int cmp = 0;
    if (r->len > limb + 6) cmp = 1;
    else {
        for (int i = 5; i >= 0 && cmp == 0; i--) {
            uint32_t ri = (limb + (unsigned)i < r->len) ? r->d[limb + (unsigned)i] : 0;
            if (ri != w[i]) cmp = ri > w[i] ? 1 : -1;
        }
        if (cmp == 0) {
            for (unsigned i = 0; i < limb && cmp == 0; i++)
                if (r->d[i]) cmp = 1;
        }
    }
    if (cmp < 0) { zi_sub_shifted_slow(r, v, shiftbits); return; }
    if (cmp == 0) { r->sign = 0; r->len = 0; return; }
    int64_t borrow = 0;
    for (unsigned i = 0; i < 6; i++) {
        int64_t s2 = (int64_t)((limb + i < r->len) ? r->d[limb + i] : 0) - w[i] - borrow;
        if (s2 < 0) { s2 += ((int64_t)1 << 32); borrow = 1; } else borrow = 0;
        if (limb + i < r->len) r->d[limb + i] = (uint32_t)s2;
    }
    unsigned k = limb + 6;
    while (borrow && k < r->len) {
        if (r->d[k] == 0) { r->d[k] = 0xFFFFFFFFu; }
        else { r->d[k] -= 1; borrow = 0; }
        k++;
    }
    zi_norm(r);
}

double zi_top_double(const zint *z, unsigned shift) {
    if (z->sign == 0) return 0.0;
    unsigned bl = zi_bitlen(z);
    if (shift >= bl) {
        /* magnitude below window: still return scaled value */
    }
    /* extract bits [shift, shift+63) into u64, then scale */
    unsigned limb = shift / 32, bit = shift % 32;
    uint64_t lo = 0;
    for (int i = 2; i >= 0; i--) {
        uint32_t li = (limb + (unsigned)i < z->len) ? z->d[limb + (unsigned)i] : 0;
        lo = (lo << 32) | li;
    }
    /* lo holds limbs [limb, limb+3); we want >> bit then take low 64 of the 96-bit window */
    /* recompute via 128-bit */
    unsigned __int128 w = 0;
    for (int i = 3; i >= 0; i--) {
        uint32_t li = (limb + (unsigned)i < z->len) ? z->d[limb + (unsigned)i] : 0;
        w = (w << 32) | li;
    }
    w >>= bit;
    uint64_t v = (uint64_t)w;   /* floor(|z|/2^shift) mod 2^64; caller picks shift so it fits */
    double res = (double)v;
    return z->sign < 0 ? -res : res;
}

int64_t zi_to_i64(const zint *z) {
    uint64_t v = 0;
    if (z->len > 0) v = z->d[0];
    if (z->len > 1) v |= (uint64_t)z->d[1] << 32;
    int64_t r = (int64_t)v;
    return z->sign < 0 ? -r : r;
}

/* extended binary gcd (HAC 14.61): g = gcd(x,y), u*x0 + v*y0 = g (x0=|a|, y0=|b|).
 * then fix signs for the original signed a, b. */
void zi_xgcd(zint *g, zint *u, zint *v, const zint *a, const zint *b) {
    zint x, y, gg, A, B, C, D, t1, t2;
    zi_init(&x); zi_init(&y); zi_init(&gg);
    zi_init(&A); zi_init(&B); zi_init(&C); zi_init(&D);
    zi_init(&t1); zi_init(&t2);
    zi_copy(&x, a); x.sign = 1;
    zi_copy(&y, b); y.sign = 1;
    zi_set_i64(&gg, 1);

    /* strip common factors of 2 */
    while (x.len && y.len && !(x.d[0] & 1) && !(y.d[0] & 1)) {
        /* x >>= 1; y >>= 1; gg <<= 1 */
        for (uint32_t i = 0; i < x.len; i++)
            x.d[i] = (x.d[i] >> 1) | ((i + 1 < x.len ? x.d[i+1] : 0) << 31);
        zi_norm(&x);
        for (uint32_t i = 0; i < y.len; i++)
            y.d[i] = (y.d[i] >> 1) | ((i + 1 < y.len ? y.d[i+1] : 0) << 31);
        zi_norm(&y);
        zi_mul_u32(&gg, 2);
    }
    zint x0, y0; zi_init(&x0); zi_init(&y0);
    zi_copy(&x0, &x); zi_copy(&y0, &y);

    zint uu, vv;  /* working copies of x, y reused as 'u' and 'v' in HAC */
    zi_init(&uu); zi_init(&vv);
    zi_copy(&uu, &x); zi_copy(&vv, &y);
    zi_set_i64(&A, 1); zi_set_i64(&B, 0);
    zi_set_i64(&C, 0); zi_set_i64(&D, 1);

#define HALVE(Z) do { \
        for (uint32_t _i = 0; _i < (Z).len; _i++) \
            (Z).d[_i] = ((Z).d[_i] >> 1) | ((_i + 1 < (Z).len ? (Z).d[_i+1] : 0) << 31); \
        zi_norm(&(Z)); \
    } while (0)

    while (uu.sign != 0) {
        while (uu.len && !(uu.d[0] & 1)) {
            HALVE(uu);
            if ((A.len && (A.d[0] & 1)) || (B.len && (B.d[0] & 1))) {
                zi_add(&A, &A, &y0);
                zi_sub(&B, &B, &x0);
            }
            HALVE(A); HALVE(B);
            /* halving signed: magnitude halving is wrong if odd; ensured even by adjust */
        }
        while (vv.len && !(vv.d[0] & 1)) {
            HALVE(vv);
            if ((C.len && (C.d[0] & 1)) || (D.len && (D.d[0] & 1))) {
                zi_add(&C, &C, &y0);
                zi_sub(&D, &D, &x0);
            }
            HALVE(C); HALVE(D);
        }
        if (zi_cmp_abs(&uu, &vv) >= 0) {
            zi_sub(&uu, &uu, &vv);
            zi_sub(&A, &A, &C);
            zi_sub(&B, &B, &D);
        } else {
            zi_sub(&vv, &vv, &uu);
            zi_sub(&C, &C, &A);
            zi_sub(&D, &D, &B);
        }
    }
    /* g = gg * vv ; u = C ; v = D, for |a|,|b| */
    zi_mul(g, &gg, &vv);
    zi_copy(u, &C);
    zi_copy(v, &D);
    if (a->sign < 0) zi_neg(u);
    if (b->sign < 0) zi_neg(v);

    zi_free(&x); zi_free(&y); zi_free(&gg);
    zi_free(&A); zi_free(&B); zi_free(&C); zi_free(&D);
    zi_free(&t1); zi_free(&t2);
    zi_free(&x0); zi_free(&y0);
    zi_free(&uu); zi_free(&vv);
#undef HALVE
}


/* ============================================================
 * Lehmer-accelerated GCD (no Bezout).  For coprimality testing.
 * Standard scheme (Knuth 4.5.2 / Cohen 1.4.2): collapse many Euclid steps
 * using the top words, then apply a 2x2 transform to the full integers.
 * Falls back to an exact big-int remainder step when the single-precision
 * cofactor matrix cannot be advanced, so the result is always the true gcd.
 * ============================================================ */

/* extract the top 'bits' (<=63) of |z| aligned to its MSB, as a uint64. */
static uint64_t zi_topbits(const zint *z, unsigned want, unsigned *outbl) {
    unsigned bl = zi_bitlen(z);
    *outbl = bl;
    if (bl == 0) return 0;
    unsigned sh = (bl > want) ? bl - want : 0;
    /* gather bits [sh, sh+want) */
    unsigned limb = sh / 32, bit = sh % 32;
    unsigned __int128 w = 0;
    for (int i = 3; i >= 0; i--) {
        uint32_t li = (limb + (unsigned)i < z->len) ? z->d[limb + (unsigned)i] : 0;
        w = (w << 32) | li;
    }
    w >>= bit;
    return (uint64_t)w;
}

/* exact x = |x| mod |y| (y!=0) via Knuth Algorithm D (word-level division).
 * Replaces the former shifted-subtraction loop whose cost was O(limbs*bits). */
static void zi_mod_exact(zint *x, const zint *y) {
    uint32_t m = y->len;
    if (m == 0 || x->len == 0) { return; }
    if (zi_cmp_abs(x, y) < 0) { x->sign = 1; return; }
    if (m == 1) {
        uint32_t d = y->d[0];
        uint64_t r = 0;
        for (uint32_t i = x->len; i-- > 0;)
            r = ((r << 32) | x->d[i]) % d;
        if (r) { x->d[0] = (uint32_t)r; x->len = 1; x->sign = 1; }
        else { x->len = 0; x->sign = 0; }
        return;
    }
    if (x->len <= 2) {          /* both operands fit one 64-bit word */
        uint64_t xv = x->len == 2 ? ((uint64_t)x->d[1] << 32) | x->d[0] : x->d[0];
        uint64_t yv = y->len == 2 ? ((uint64_t)y->d[1] << 32) | y->d[0] : y->d[0];
        uint64_t r = xv % yv;
        if (r == 0) { x->len = 0; x->sign = 0; }
        else if (r <= 0xFFFFFFFFu) { x->d[0] = (uint32_t)r; x->len = 1; x->sign = 1; }
        else {
            x->d[0] = (uint32_t)r;
            x->d[1] = (uint32_t)(r >> 32);
            x->len = 2;
            x->sign = 1;
        }
        return;
    }
    /* normalize v so its top limb has the MSB set */
    unsigned s = 0;
    {
        uint32_t top = y->d[m - 1];
        while (!(top & 0x80000000u)) { top <<= 1; s++; }
    }
    uint32_t n = x->len;
    uint32_t su[256], sv[256];
    int heap = !(n + 2 <= 256 && m <= 256);
    uint32_t *u = heap ? malloc((size_t)(n + 2) * 4) : su;
    uint32_t *v = heap ? malloc((size_t)m * 4) : sv;
    if (!u || !v) { if (heap) { free(u); free(v); } return; }
    if (s) {
        for (uint32_t i = m; i-- > 1;)
            v[i] = (y->d[i] << s) | (y->d[i - 1] >> (32 - s));
        v[0] = y->d[0] << s;
        u[n] = x->d[n - 1] >> (32 - s);
        for (uint32_t i = n; i-- > 1;)
            u[i] = (x->d[i] << s) | (x->d[i - 1] >> (32 - s));
        u[0] = x->d[0] << s;
    } else {
        memcpy(v, y->d, (size_t)m * 4);
        memcpy(u, x->d, (size_t)n * 4);
        u[n] = 0;
    }
    const uint64_t B = 0x100000000ULL;
    for (uint32_t j = n - m + 1; j-- > 0;) {
        uint64_t num = ((uint64_t)u[j + m] << 32) | u[j + m - 1];
        uint64_t qhat = num / v[m - 1];
        uint64_t rhat = num - qhat * v[m - 1];
        while (qhat >= B || qhat * v[m - 2] > ((rhat << 32) | u[j + m - 2])) {
            qhat--;
            rhat += v[m - 1];
            if (rhat >= B) break;
        }
        uint64_t carry = 0;
        int64_t borrow = 0;
        for (uint32_t i = 0; i < m; i++) {
            uint64_t prod = qhat * v[i] + carry;
            carry = prod >> 32;
            int64_t t = (int64_t)u[j + i] - (int64_t)(uint32_t)prod - borrow;
            if (t < 0) { t += (int64_t)B; borrow = 1; } else borrow = 0;
            u[j + i] = (uint32_t)t;
        }
        int64_t t = (int64_t)u[j + m] - (int64_t)carry - borrow;
        if (t < 0) {                    /* qhat one too large: add divisor back */
            u[j + m] = (uint32_t)(t + (int64_t)B);
            uint64_t c = 0;
            for (uint32_t i = 0; i < m; i++) {
                uint64_t sum = (uint64_t)u[j + i] + v[i] + c;
                u[j + i] = (uint32_t)sum;
                c = sum >> 32;
            }
            u[j + m] = (uint32_t)((uint64_t)u[j + m] + c);
        } else {
            u[j + m] = (uint32_t)t;
        }
    }
    if (s) {
        for (uint32_t i = 0; i < m - 1; i++)
            u[i] = (u[i] >> s) | (u[i + 1] << (32 - s));
        u[m - 1] >>= s;
    }
    uint32_t rl = m;
    while (rl && u[rl - 1] == 0) rl--;
    if (rl == 0) { x->len = 0; x->sign = 0; }
    else {
        zi_reserve(x, rl);
        memcpy(x->d, u, (size_t)rl * 4);
        x->len = rl;
        x->sign = 1;
    }
    if (heap) { free(u); free(v); }
}

/* r = a * m (|m| < 2^62), allocation-free beyond capacity growth; r != a. */
static void zi_mul_i64(zint *r, const zint *a, int64_t m) {
    if (m == 0 || a->sign == 0) { r->sign = 0; r->len = 0; return; }
    uint64_t mag = m < 0 ? (uint64_t)(-(m + 1)) + 1 : (uint64_t)m;
    uint32_t lo = (uint32_t)mag, hi = (uint32_t)(mag >> 32);
    uint32_t alen = a->len;
    zi_reserve(r, alen + 2);
    uint64_t carry = 0;
    for (uint32_t i = 0; i < alen; i++) {
        uint64_t t = (uint64_t)a->d[i] * lo + carry;
        r->d[i] = (uint32_t)t;
        carry = t >> 32;
    }
    r->d[alen] = (uint32_t)carry;
    uint32_t rlen = alen + 1;
    if (hi) {
        carry = 0;
        for (uint32_t i = 0; i < alen; i++) {
            uint64_t t = (uint64_t)a->d[i] * hi + r->d[i + 1] + carry;
            r->d[i + 1] = (uint32_t)t;
            carry = t >> 32;
        }
        r->d[alen + 1] = (uint32_t)carry;
        rlen = alen + 2;
    }
    r->len = rlen;
    r->sign = (m < 0) ? -a->sign : a->sign;
    zi_norm(r);
}

void zi_gcd(zint *g, const zint *a, const zint *b) {
    zint x, y, t, nx, ny, p1, p2; zi_init(&x); zi_init(&y); zi_init(&t);
    zi_init(&nx); zi_init(&ny); zi_init(&p1); zi_init(&p2);
    zi_copy(&x, a); x.sign = (x.len ? 1 : 0);
    zi_copy(&y, b); y.sign = (y.len ? 1 : 0);
    if (x.sign == 0) { zi_copy(g, &y); goto done; }
    if (y.sign == 0) { zi_copy(g, &x); goto done; }
    if (zi_cmp_abs(&x, &y) < 0) { zi_copy(&t, &x); zi_copy(&x, &y); zi_copy(&y, &t); }

    while (y.sign != 0) {
        unsigned xb = zi_bitlen(&x), yb = zi_bitlen(&y);
        if (xb - yb > 40 || xb <= 64) {
            /* magnitudes far apart, or small enough: one exact remainder step */
            zi_mod_exact(&x, &y);
            zi_copy(&t, &x); zi_copy(&x, &y); zi_copy(&y, &t);
            continue;
        }
        /* Lehmer: take aligned top ~62 bits of x and y (same shift = xb-62). */
        unsigned sh = xb - 62;
        uint64_t xt, yt; unsigned d1, d2;
        xt = zi_topbits(&x, 62, &d1);
        /* y aligned to the SAME shift as x (not its own MSB) */
        {
            unsigned limb = sh / 32, bit = sh % 32;
            unsigned __int128 w = 0;
            for (int i = 3; i >= 0; i--) {
                uint32_t li = (limb + (unsigned)i < y.len) ? y.d[limb + (unsigned)i] : 0;
                w = (w << 32) | li;
            }
            w >>= bit; yt = (uint64_t)w; (void)d2;
        }
        (void)d1;
        /* single-precision Euclid with Lehmer cofactor matrix [[A,B],[C,D]]:
         * (x,y) ~ (xt,yt); maintain x = A*X+B*Y, y = C*X+D*Y in window. */
        int64_t A = 1, B = 0, C = 0, D = 1;
        uint64_t u = xt, w2 = yt;
        int steps = 0;
        for (;;) {
            if (w2 + (uint64_t)C == 0 || w2 + (uint64_t)D == 0) break;
            uint64_t q = u / w2;
            /* Lehmer/Cohen safety test on cofactors */
            int64_t nA = A - (int64_t)q * C;
            int64_t nB = B - (int64_t)q * D;
            uint64_t nu = u - q * w2;
            /* guard: stop if the linear-combination approximation may be wrong */
            if (nu < (uint64_t)(-nA < 0 ? -nA : nA) ||
                (w2 - nu) < (uint64_t)((D - nB) < 0 ? -(D - nB) : (D - nB)))
                break;
            A = C; B = D; C = nA; D = nB;
            u = w2; w2 = nu;
            steps++;
            if (steps > 60) break;
        }
        if (steps == 0) {
            /* couldn't advance in single precision: exact step */
            zi_mod_exact(&x, &y);
            zi_copy(&t, &x); zi_copy(&x, &y); zi_copy(&y, &t);
            continue;
        }
        /* apply matrix: (x', y') = (A*x + B*y, C*x + D*y), then take abs.
         * Buffers p1/p2 are reused across iterations (no per-step allocations). */
        zi_mul_i64(&p1, &x, A);
        zi_mul_i64(&p2, &y, B);
        zi_add(&nx, &p1, &p2);
        zi_mul_i64(&p1, &x, C);
        zi_mul_i64(&p2, &y, D);
        zi_add(&ny, &p1, &p2);
        nx.sign = nx.len ? nx.sign : 0;
        ny.sign = ny.len ? ny.sign : 0;
        /* x,y <- |nx|,|ny| */
        zi_copy(&x, &nx); x.sign = (x.len ? 1 : 0);
        zi_copy(&y, &ny); y.sign = (y.len ? 1 : 0);
        if (zi_cmp_abs(&x, &y) < 0) { zi_copy(&t, &x); zi_copy(&x, &y); zi_copy(&y, &t); }
    }
    zi_copy(g, &x);
done:
    zi_free(&x); zi_free(&y); zi_free(&t); zi_free(&nx); zi_free(&ny);
    zi_free(&p1); zi_free(&p2);
}
