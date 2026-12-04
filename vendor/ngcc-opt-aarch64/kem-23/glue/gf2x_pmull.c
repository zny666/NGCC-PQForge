/* PQForge kem-23: replace the reference bit-serial Karatsuba GF(2) product
 * with a PMULL convolution kernel.  All exported entry points keep the exact
 * reference semantics: o = a1 * a2 mod (X^PARAM_N - 1) over GF(2). */
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include "gf2x.h"
#include "vector.h"

void pqf_gf2x_mul(uint64_t *r, const uint64_t *a, const uint64_t *b, size_t n);

/* Word-level Karatsuba above a PMULL schoolbook base.  The 16*n scratch
 * budget matches the reference recursion bound (< 16*n words for all levels). */
#define PQF_KARATSUBA_BASE 32
#define PQF_KARATSUBA_TMP (16 * VEC_N_SIZE_64)

static void pqf_karatsuba(uint64_t *r, const uint64_t *a, const uint64_t *b,
                          size_t n, uint64_t *tmp) {
    if (n <= PQF_KARATSUBA_BASE) {
        pqf_gf2x_mul(r, a, b, n);
        return;
    }
    size_t m = n >> 1;
    size_t n1 = n - m;
    uint64_t *z0 = tmp;
    uint64_t *z2 = z0 + 2 * m;
    uint64_t *zmid = z2 + 2 * n1;
    uint64_t *ta = zmid + 2 * n1;
    uint64_t *tb = ta + n1;
    uint64_t *child = tb + n1;

    pqf_karatsuba(z0, a, b, m, child);
    pqf_karatsuba(z2, a + m, b + m, n1, child);
    for (size_t i = 0; i < n1; ++i) {
        uint64_t loa = i < m ? a[i] : 0;
        uint64_t lob = i < m ? b[i] : 0;
        ta[i] = loa ^ a[m + i];
        tb[i] = lob ^ b[m + i];
    }
    pqf_karatsuba(zmid, ta, tb, n1, child);

    memset(r, 0, 2 * n * sizeof(uint64_t));
    for (size_t i = 0; i < 2 * m; ++i)
        r[i] ^= z0[i];
    for (size_t i = 0; i < 2 * n1; ++i)
        r[2 * m + i] ^= z2[i];
    for (size_t i = 0; i < 2 * n1; ++i) {
        uint64_t low = i < 2 * m ? z0[i] : 0;
        r[m + i] ^= zmid[i] ^ low ^ z2[i];
    }
}

static void pqf_reduce(uint64_t *o, const uint64_t *a) {
    const size_t n = VEC_N_SIZE_64;
    const unsigned shift = PARAM_N & 0x3f;
    if (shift) {
        for (size_t i = 0; i < n; ++i)
            o[i] = a[i] ^ (a[i + n - 1] >> shift) ^ (a[i + n] << (64 - shift));
    } else {
        for (size_t i = 0; i < n; ++i)
            o[i] = a[i] ^ a[i + n];
    }
    o[n - 1] &= BITMASK;
}

void vect_mul_1(uint64_t *o, const uint64_t *a1, const uint64_t *a2) {
    uint64_t product[2 * VEC_N_SIZE_64];
    uint64_t tmp[PQF_KARATSUBA_TMP];
    pqf_karatsuba(product, a1, a2, VEC_N_SIZE_64, tmp);
    pqf_reduce(o, product);
}

void vect_mul_2(uint64_t z[2][VEC_N_SIZE_64], const uint64_t h[2][VEC_N_SIZE_64],
                const uint64_t y[2][VEC_N_SIZE_64]) {
    uint64_t t[VEC_N_SIZE_64], u[VEC_N_SIZE_64], v[VEC_N_SIZE_64];

    vect_mul_1(z[0], y[0], h[0]);
    vect_mul_1(t, y[1], h[1]);
    vect_add(u, y[0], y[1], VEC_N_SIZE_64);
    vect_add(v, h[0], h[1], VEC_N_SIZE_64);
    vect_mul_1(v, u, v);
    for (size_t i = 0; i < VEC_N_SIZE_64; ++i) {
        z[0][i] ^= t[i];
        z[1][i] = z[0][i] ^ v[i];
    }
}

void vect_mul_4(uint64_t z[4][VEC_N_SIZE_64], const uint64_t h[4][VEC_N_SIZE_64],
                const uint64_t y[4][VEC_N_SIZE_64]) {
    uint64_t u[4][VEC_N_SIZE_64];
    uint64_t v[4][VEC_N_SIZE_64];

    vect_mul_2(z, h, y);
    vect_mul_2(v, h + 2, y + 2);
    vect_add(u[0], h[0], h[2], VEC_N_SIZE_64);
    vect_add(u[1], h[1], h[3], VEC_N_SIZE_64);
    vect_add(u[2], y[0], y[2], VEC_N_SIZE_64);
    vect_add(u[3], y[1], y[3], VEC_N_SIZE_64);
    vect_mul_2(v + 2, u, u + 2);
    for (int i = 0; i < 4; ++i)
        vect_add(z[i], z[i & 1], v[i], VEC_N_SIZE_64);
}

void vect_mul(uint64_t z[PARAM_L][VEC_N_SIZE_64], const uint64_t h[PARAM_L][VEC_N_SIZE_64],
              const uint64_t y[PARAM_L][VEC_N_SIZE_64]) {
#if PARAM_L == 2
    vect_mul_2(z, h, y);
#elif PARAM_L == 4
    vect_mul_4(z, h, y);
#else
#error "PARAM_L must be in {2,4}"
#endif
}
