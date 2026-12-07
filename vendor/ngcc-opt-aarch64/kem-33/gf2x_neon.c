/* Sparse rotations in F2[X]/(X^PARAM_N-1), split into contiguous spans. */
#include "gf2x.h"
#include <arm_neon.h>
#include <string.h>

static uint64_t low_mask(unsigned bits)
{
    return (UINT64_C(1) << bits) - 1;
}

/* XOR src[0:bits] into dst[shift:shift+bits]. */
static void prefix_shift(uint64_t *dst, const uint64_t *src,
                         uint32_t bits, uint32_t shift)
{
    uint32_t words = bits >> 6, base = shift >> 6, i = 0;
    unsigned off = shift & 63, tail = bits & 63;
    if (!off) {
        for (; i + 2 <= words; i += 2)
            vst1q_u64(dst + base + i, veorq_u64(vld1q_u64(dst + base + i),
                                               vld1q_u64(src + i)));
        for (; i < words; ++i) dst[base + i] ^= src[i];
        if (tail) dst[base + words] ^= src[words] & low_mask(tail);
        return;
    }
    if (words) dst[base] ^= src[0] << off;
    i = words ? 1 : 0;
    int64x2_t left = vdupq_n_s64(off), right = vdupq_n_s64((int)off - 64);
    for (; i + 2 <= words; i += 2) {
        uint64x2_t x = vorrq_u64(vshlq_u64(vld1q_u64(src + i), left),
                                 vshlq_u64(vld1q_u64(src + i - 1), right));
        vst1q_u64(dst + base + i, veorq_u64(vld1q_u64(dst + base + i), x));
    }
    for (; i < words; ++i)
        dst[base + i] ^= (src[i] << off) | (src[i - 1] >> (64 - off));
    uint64_t last = tail ? src[words] & low_mask(tail) : 0;
    uint64_t carry = words ? src[words - 1] >> (64 - off) : 0;
    /* A nonzero shift with a word offset always leaves a valid last word. */
    dst[base + words] ^= (last << off) | carry;
    if (tail + off > 64) dst[base + words + 1] ^= last >> (64 - off);
}

/* XOR src[start:PARAM_N] into dst[0:PARAM_N-start]. */
static void suffix_shift(uint64_t *dst, const uint64_t *src, uint32_t start)
{
    uint32_t bits = PARAM_N - start, words = bits >> 6, base = start >> 6, i = 0;
    unsigned off = start & 63, tail = bits & 63;
    if (!off) {
        for (; i + 2 <= words; i += 2)
            vst1q_u64(dst + i, veorq_u64(vld1q_u64(dst + i), vld1q_u64(src + base + i)));
        for (; i < words; ++i) dst[i] ^= src[base + i];
        if (tail) dst[words] ^= src[base + words] & low_mask(tail);
        return;
    }
    int64x2_t right = vdupq_n_s64(-(int)off), left = vdupq_n_s64(64 - off);
    for (; i + 2 <= words; i += 2) {
        uint64x2_t x = vorrq_u64(vshlq_u64(vld1q_u64(src + base + i), right),
                                 vshlq_u64(vld1q_u64(src + base + i + 1), left));
        vst1q_u64(dst + i, veorq_u64(vld1q_u64(dst + i), x));
    }
    for (; i < words; ++i)
        dst[i] ^= (src[base + i] >> off) | (src[base + i + 1] << (64 - off));
    if (tail) {
        uint64_t x = src[base + words] >> off;
        if (tail + off > 64) x |= src[base + words + 1] << (64 - off);
        dst[words] ^= x & low_mask(tail);
    }
}

static void rotate_xor(uint64_t *out, const uint64_t *dense, uint32_t shift)
{
    prefix_shift(out, dense, PARAM_N - shift, shift);
    if (shift) suffix_shift(out, dense, PARAM_N - shift);
}

void ring_mul_by_support(uint64_t *out, const uint64_t *dense,
                         const uint32_t *support, uint16_t weight)
{
    memset(out, 0, VEC_N_SIZE_64 * sizeof(uint64_t));
    for (uint16_t i = 0; i < weight; ++i) rotate_xor(out, dense, support[i]);
    out[VEC_N_SIZE_64 - 1] &= QUBE_TAIL_MASK(PARAM_N);
}

void vect_mul(uint64_t *out, const uint64_t *a, const uint64_t *b)
{
    memset(out, 0, VEC_N_SIZE_64 * sizeof(uint64_t));
    for (uint32_t i = 0; i < PARAM_N; ++i)
        if ((b[i >> 6] >> (i & 63)) & 1) rotate_xor(out, a, i);
    out[VEC_N_SIZE_64 - 1] &= QUBE_TAIL_MASK(PARAM_N);
}
