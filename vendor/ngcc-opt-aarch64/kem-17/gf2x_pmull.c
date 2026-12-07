#include "gf2x.h"
#include "parameters.h"
#include <arm_neon.h>
#include <stdint.h>
#include <string.h>

/* Fixed, public operand sizes. PMULL handles the leaf polynomial products;
 * unequal Karatsuba halves are zero extended only for the middle product. */
static void leaf(uint64_t *r, const uint64_t *a, const uint64_t *b, size_t n)
{
    /* Accumulate one product diagonal in SIMD registers before extracting
     * its two halves, rather than updating two memory words per PMULL. */
    uint64_t carry = 0;
    for (size_t d = 0; d < 2 * n - 1; ++d) {
        uint64x2_t sum = vdupq_n_u64(0);
        size_t first = d >= n ? d - n + 1 : 0;
        size_t last = d < n ? d : n - 1;
        for (size_t i = first; i <= last; ++i)
            sum = veorq_u64(sum, vreinterpretq_u64_p128(vmull_p64(a[i], b[d-i])));
        r[d] = carry ^ vgetq_lane_u64(sum, 0);
        carry = vgetq_lane_u64(sum, 1);
    }
    r[2*n-1] = carry;
}

static void multiply(uint64_t *r, const uint64_t *a, const uint64_t *b,
                     size_t n, uint64_t *scratch)
{
    if (n <= 16) {
        leaf(r, a, b, n);
        return;
    }
    const size_t lo = n / 2, hi = n - lo;
    uint64_t *z0 = scratch, *z2 = z0 + 2 * lo;
    uint64_t *zm = z2 + 2 * hi, *ta = zm + 2 * hi;
    uint64_t *tb = ta + hi, *child = tb + hi;
    multiply(z0, a, b, lo, child);
    multiply(z2, a + lo, b + lo, hi, child);
    for (size_t i = 0; i < hi; ++i) {
        ta[i] = a[lo + i] ^ (i < lo ? a[i] : 0);
        tb[i] = b[lo + i] ^ (i < lo ? b[i] : 0);
    }
    multiply(zm, ta, tb, hi, child);
    memset(r, 0, 2 * n * sizeof(*r));
    memcpy(r, z0, 2 * lo * sizeof(*r));
    memcpy(r + 2 * lo, z2, 2 * hi * sizeof(*r));
    for (size_t i = 0; i < 2 * hi; ++i)
        r[lo + i] ^= zm[i] ^ z2[i] ^ (i < 2 * lo ? z0[i] : 0);
}

void vect_mul(uint64_t *o, const uint64_t *a, const uint64_t *b)
{
    uint64_t full[2 * VEC_N_SIZE_64], scratch[16 * VEC_N_SIZE_64];
    multiply(full, a, b, VEC_N_SIZE_64, scratch);
    for (size_t i = 0; i < VEC_N_SIZE_64; ++i)
        o[i] = full[i] ^ (full[i + VEC_N_SIZE_64 - 1] >> (PARAM_N % 64))
               ^ (full[i + VEC_N_SIZE_64] << (64 - PARAM_N % 64));
    o[VEC_N_SIZE_64 - 1] &= BITMASK(PARAM_N, 64);
}
