/* Deferred only. Independent coefficient oracle, no timing API. */
#include <stdio.h>
#include "guard.h"
#include "ntl.h"

void bike_rotation(uint8_t *, const uint8_t *, uint32_t);

void ref_ntl_add(uint8_t *, const uint8_t *, const uint8_t *);
void ref_ntl_mod_mul(uint8_t *, const uint8_t *, const uint8_t *);
void ref_ntl_mod_inv(uint8_t *, const uint8_t *);
void ref_ntl_split_polynomial(uint8_t *, uint8_t *, const uint8_t *);

static unsigned coefficient(const uint8_t *p, size_t k)
{
    return (p[k / 8] >> (k % 8)) & 1;
}

static void oracle_rotate(uint8_t *out, const uint8_t *p, size_t shift)
{
    for (size_t k = 0; k < R_BITS; ++k)
        out[((k + shift) % R_BITS) / 8] ^=
            (uint8_t)(coefficient(p, k) << (((k + shift) % R_BITS) % 8));
}

static void oracle_product(uint8_t *out, const uint8_t *a, const uint8_t *b)
{
    memset(out, 0, R_SIZE);
    for (size_t k = 0; k < R_BITS; ++k)
        if (coefficient(a, k))
            oracle_rotate(out, b, k);
}

static void fill(uint8_t *p, size_t n, unsigned salt)
{
    uint32_t x = UINT32_C(0x92de001d) ^ salt;
    for (size_t i = 0; i < n; ++i) {
        x ^= x << 13; x ^= x >> 17; x ^= x << 5;
        p[i] = (uint8_t)x;
    }
}

static void partial_overlap(int end)
{
    const ptrdiff_t offsets[] = {0, 1, -1, 7, -7, 16, -16,
                                (ptrdiff_t)R_SIZE - 1, 1 - (ptrdiff_t)R_SIZE};
    guard_t x = guarded(3 * R_SIZE, end), y = guarded(3 * R_SIZE, end);
    guard_t a = guarded(R_SIZE, end);
    memset(a.p, 0, R_SIZE); a.p[0] = 1;
    for (size_t i = 0; i < sizeof(offsets) / sizeof(offsets[0]); ++i) {
        uint8_t *xp = x.p + R_SIZE, *yp = y.p + R_SIZE;
        fill(x.p, x.len, (unsigned)i);
        memcpy(y.p, x.p, x.len);
        ntl_mod_mul(xp + offsets[i], a.p, xp);
        ref_ntl_mod_mul(yp + offsets[i], a.p, yp);
        require(memcmp(x.p, y.p, x.len) == 0);
        fill(x.p, x.len, (unsigned)i);
        memcpy(y.p, x.p, x.len);
        ntl_add(xp + offsets[i], xp, a.p);
        ref_ntl_add(yp + offsets[i], yp, a.p);
        require(memcmp(x.p, y.p, x.len) == 0);
        /* A surviving unit/zero input bounds the reference inverse cost. */
        memset(x.p, 0, x.len); xp[0] = 1;
        memcpy(y.p, x.p, x.len);
        ntl_mod_inv(xp + offsets[i], xp);
        ref_ntl_mod_inv(yp + offsets[i], yp);
        require(memcmp(x.p, y.p, x.len) == 0);
        guard_check(&x); guard_check(&y); guard_check(&a);
    }
    guard_free(x); guard_free(y); guard_free(a);
}

int main(int argc, char **argv)
{
    require(argc == 1 || (argc == 2 && strcmp(argv[1], "--exhaustive") == 0));
    const int exhaustive = argc == 2;
    for (int end = 0; end < 2; ++end) {
        guard_t a = guarded(R_SIZE, end), b = guarded(R_SIZE, end);
        guard_t c = guarded(R_SIZE, end), d = guarded(R_SIZE, end);
        guard_t e = guarded(N_SIZE, end), f = guarded(R_SIZE, end);
        guard_t h = guarded(R_SIZE, end);
        uint8_t *want = malloc(R_SIZE);
        require(want != NULL);
        fill(b.p, R_SIZE, 17);
        /* Normal gate covers every shift residue and both wrap boundaries.
         * The explicitly requested extended gate exhausts all r offsets. */
        for (size_t shift = 0; shift < R_BITS; ++shift) {
            if (!exhaustive && shift >= 128 && shift + 128 < R_BITS &&
                shift != R_BITS / 2 && shift != R_BITS / 2 + 1)
                continue;
            memset(c.p, 0x5a, R_SIZE); memcpy(want, c.p, R_SIZE);
            oracle_rotate(want, b.p, shift);
            bike_rotation(c.p, b.p, (uint32_t)shift);
            require(memcmp(want, c.p, R_SIZE) == 0);
            guard_check(&b); guard_check(&c);
        }
        /* Independent inverse: g[k]+g[k-1]+g[k-2]=delta[k,0].
         * For r=1 mod 3 the period is (1,0,1); for r=2 it is (0,1,1). */
        require(R_BITS % 3 != 0);
        memset(a.p, 0, R_SIZE); a.p[0] = 7;
        memset(want, 0, R_SIZE);
        for (size_t k = 0; k < R_BITS; ++k) {
            unsigned bit = k % 3 == 2 ||
                (R_BITS % 3 == 1 ? k % 3 == 0 : k % 3 == 1);
            want[k / 8] |= (uint8_t)(bit << (k % 8));
        }
        ntl_mod_inv(c.p, a.p);
        require(memcmp(c.p, want, R_SIZE) == 0);
        oracle_product(want, a.p, c.p);
        require(want[0] == 1);
        for (size_t k = 1; k < R_SIZE; ++k) require(want[k] == 0);
        a.p[R_SIZE - 1] |= (uint8_t)(0xffU << (R_BITS % 8));
        ntl_mod_inv(d.p, a.p);
        require(memcmp(c.p, d.p, R_SIZE) == 0);
        /* Reciprocal of x^s is x^(r-s), independent of Euclid. */
        const size_t mono[] = {1, 7, 8, 63, 64, 65, R_BITS / 2, R_BITS - 1};
        for (size_t i = 0; i < sizeof(mono) / sizeof(mono[0]); ++i) {
            memset(a.p, 0, R_SIZE); memset(want, 0, R_SIZE);
            a.p[mono[i] / 8] = (uint8_t)(1U << (mono[i] % 8));
            size_t inverse = R_BITS - mono[i];
            want[inverse / 8] = (uint8_t)(1U << (inverse % 8));
            ntl_mod_inv(c.p, a.p);
            require(memcmp(c.p, want, R_SIZE) == 0);
        }
        for (unsigned test = 0; test < 24; ++test) {
            memset(a.p, 0, R_SIZE);
            /* Sparse operand keeps the independent O(r*weight) oracle bounded. */
            for (unsigned j = 0; j < test + 1; ++j) {
                size_t k = (size_t)(test * 1709U + j * 631U) % R_BITS;
                a.p[k / 8] ^= (uint8_t)(1U << (k % 8));
            }
            oracle_product(want, a.p, b.p);
            ntl_mod_mul(c.p, a.p, b.p);
            require(memcmp(want, c.p, R_SIZE) == 0);
            ntl_mod_mul(d.p, b.p, a.p);
            require(memcmp(want, d.p, R_SIZE) == 0);
        }
        /* Zero, unit, monomial, and non-invertible even-weight polynomial. */
        for (unsigned test = 0; test < 4; ++test) {
            memset(a.p, 0, R_SIZE);
            if (test) a.p[0] = test == 3 ? 3 : 1;
            if (test == 2) { a.p[0] = 0; a.p[(R_BITS - 1) / 8] |=
                    (uint8_t)(1U << ((R_BITS - 1) % 8)); }
            ref_ntl_mod_inv(d.p, a.p); ntl_mod_inv(c.p, a.p);
            require(memcmp(c.p, d.p, R_SIZE) == 0);
            oracle_product(want, a.p, c.p);
            require(want[0] == (test == 1 || test == 2));
            for (size_t k = 1; k < R_SIZE; ++k) require(want[k] == 0);
        }
        fill(a.p, R_SIZE, 99);
        memset(want, 0, R_SIZE);
        for (size_t k = 0; k < R_BITS; ++k)
            want[k / 8] |= (uint8_t)((coefficient(a.p, k) ^
                                      coefficient(b.p, k)) << (k % 8));
        ref_ntl_add(d.p, a.p, b.p); ntl_add(c.p, a.p, b.p);
        require(memcmp(c.p, want, R_SIZE) == 0);
        require(memcmp(c.p, d.p, R_SIZE) == 0);
        memcpy(c.p, a.p, R_SIZE); ntl_add(c.p, c.p, b.p);
        require(memcmp(c.p, d.p, R_SIZE) == 0);
        fill(e.p, N_SIZE, 28);
        ntl_split_polynomial(c.p, d.p, e.p);
        ref_ntl_split_polynomial(f.p, h.p, e.p);
        require(memcmp(c.p, f.p, R_SIZE) == 0);
        require(memcmp(d.p, h.p, R_SIZE) == 0);
        for (size_t k = 0; k < R_BITS; ++k) {
            require(coefficient(c.p, k) == coefficient(e.p, k));
            require(coefficient(d.p, k) == coefficient(e.p, R_BITS + k));
        }
        /* Exact output aliases intentionally retain reference clear-before-read. */
        memcpy(c.p, a.p, R_SIZE); memcpy(d.p, a.p, R_SIZE);
        ntl_mod_mul(c.p, c.p, b.p); ref_ntl_mod_mul(d.p, d.p, b.p);
        require(memcmp(c.p, d.p, R_SIZE) == 0);
        memcpy(c.p, b.p, R_SIZE); memcpy(d.p, b.p, R_SIZE);
        ntl_mod_mul(c.p, a.p, c.p); ref_ntl_mod_mul(d.p, a.p, d.p);
        require(memcmp(c.p, d.p, R_SIZE) == 0);
        memcpy(c.p, a.p, R_SIZE); memcpy(d.p, a.p, R_SIZE);
        ntl_mod_inv(c.p, c.p); ref_ntl_mod_inv(d.p, d.p);
        require(memcmp(c.p, d.p, R_SIZE) == 0);
        free(want);
        guard_free(a); guard_free(b); guard_free(c); guard_free(d);
        guard_free(e); guard_free(f); guard_free(h);
        partial_overlap(end);
    }
    puts("POLY_ORACLE_PASS");
    return 0;
}
