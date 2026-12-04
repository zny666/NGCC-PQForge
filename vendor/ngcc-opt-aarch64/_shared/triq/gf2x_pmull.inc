/*
 * Shared TriQ GF(2)[x] multiplication overlay for kex-09 / kem-37.
 *
 * The reference gf2x.c implements each 64-bit limb product as 64
 * conditional XOR passes (schoolbook_mul), so a single vect_mul call
 * dominates keygen/encaps/decaps and the complete KEX exchange.
 *
 * This overlay keeps the reference semantics (product modulo X^PARAM_N - 1)
 * but computes 64x64 carry-less products with AArch64 PMULL (FEAT_PMULL)
 * and uses uneven Karatsuba splitting at the limb level.  Every loop bound
 * and memory access is independent of operand bits, so the data flow stays
 * constant time; only public sizes select the recursion path.
 */

#include "gf2x.h"
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <arm_neon.h>
#include "parameters.h"

#ifndef PQF_TRIQ_BASE
#define PQF_TRIQ_BASE 16
#endif

/* r[0..1] ^= a * b over GF(2)[x], where a, b are 64-bit polynomials. */
static inline void pqf_triq_clmul_acc(uint64_t *r, uint64_t a, uint64_t b) {
    poly128_t product = vmull_p64((poly64_t)a, (poly64_t)b);
    uint64x2_t bits = vreinterpretq_u64_p128(product);
    vst1q_u64(r, veorq_u64(vld1q_u64(r), bits));
}

static void pqf_triq_schoolbook(uint64_t *r, const uint64_t *a,
                                const uint64_t *b, size_t n) {
    memset(r, 0, 2 * n * sizeof(uint64_t));
    for (size_t i = 0; i < n; i++) {
        uint64_t ai = a[i];
        for (size_t j = 0; j < n; j++) {
            pqf_triq_clmul_acc(&r[i + j], ai, b[j]);
        }
    }
}

/*
 * Karatsuba product of n-limb polynomials.  n may be odd: the operands are
 * split into m = n/2 and n1 = n - m limbs.  r receives 2*n limbs.
 * tmp must provide at least 4*n + 8*n/2 words.
 */
static void pqf_triq_karatsuba(uint64_t *r, const uint64_t *a,
                               const uint64_t *b, size_t n, uint64_t *tmp) {
    if (n <= PQF_TRIQ_BASE) {
        pqf_triq_schoolbook(r, a, b, n);
        return;
    }

    size_t m = n >> 1;
    size_t n1 = n - m;
    uint64_t *z0 = tmp;
    uint64_t *z1 = z0 + 2 * m;
    uint64_t *z2 = z1 + 2 * n1;
    uint64_t *ta = z2 + 2 * n1;
    uint64_t *tb = ta + n1;
    uint64_t *child = tb + n1;

    for (size_t i = 0; i < n1; i++) {
        uint64_t loa = (i < m) ? a[i] : 0;
        uint64_t lob = (i < m) ? b[i] : 0;
        ta[i] = loa ^ a[m + i];
        tb[i] = lob ^ b[m + i];
    }

    pqf_triq_karatsuba(z0, a, b, m, child);
    pqf_triq_karatsuba(z1, ta, tb, n1, child);
    pqf_triq_karatsuba(z2, a + m, b + m, n1, child);

    memcpy(r, z0, 2 * m * sizeof(uint64_t));
    memcpy(r + 2 * m, z2, 2 * n1 * sizeof(uint64_t));
    for (size_t i = 0; i < 2 * n1; i++) {
        uint64_t middle = z1[i] ^ z2[i];
        if (i < 2 * m) {
            middle ^= z0[i];
        }
        r[m + i] ^= middle;
    }
}

/* Same X^PARAM_N - 1 folding as the reference reduce(). */
static void pqf_triq_reduce(uint64_t *o, const uint64_t *a) {
    const unsigned shift = PARAM_N & 0x3f;
    for (size_t i = 0; i < VEC_N_SIZE_64; i++) {
        uint64_t high = a[i + VEC_N_SIZE_64 - 1] >> shift;
        uint64_t carry = a[i + VEC_N_SIZE_64] << (64 - shift);
        o[i] = a[i] ^ high ^ carry;
    }
    o[VEC_N_SIZE_64 - 1] &= BITMASK(PARAM_N, 64);
}

void vect_mul(uint64_t *o, const uint64_t *a1, const uint64_t *a2) {
    size_t n = VEC_N_SIZE_64;
    uint64_t *buffer = (uint64_t *)malloc((10 * n + 64) * sizeof(uint64_t));
    if (buffer == NULL) {
        memset(o, 0, n * sizeof(uint64_t));
        return;
    }
    uint64_t *product = buffer + 8 * n;

    memset(product, 0, 2 * n * sizeof(uint64_t));
    pqf_triq_karatsuba(product, a1, a2, n, buffer);
    pqf_triq_reduce(o, product);

    free(buffer);
}
