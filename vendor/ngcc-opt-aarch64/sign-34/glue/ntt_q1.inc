/* The reference integer representation, roots and normalization are unchanged.
 * Only canonical-residue transform and pointwise loops move to assembly.
 */
#include <assert.h>
#include <stdint.h>
#include <stdalign.h>
#include "yuanyang_inner.h"
#include "ntttable.h"
#include "ntt.h"
#include "ntt_asm.h"

static uint32_t
yy_q1_mont(uint32_t a, uint32_t b)
{
    uint64_t z = (uint64_t)a * b;
    uint32_t m = (uint32_t)z * QNTT_Q0I;
    uint32_t d = (uint32_t)((z + (uint64_t)m * QNTT) >> 32) - QNTT;
    return d + (QNTT & -(d >> 31));
}

static uint32_t
yy_q1_add(uint32_t a, uint32_t b)
{
    uint32_t d = a + b - QNTT;
    return d + (QNTT & -(d >> 31));
}

static uint32_t
yy_q1_norm64(int64_t x)
{
    uint64_t ux = (uint64_t)x;
    uint64_t sign = (uint64_t)0 - (uint64_t)(x < 0);
    uint64_t mag = (ux ^ sign) - sign;
    for (unsigned i = 0; i < 3; i++) {
        uint64_t hi = mag >> 31;
        mag = (mag & UINT64_C(0x7FFFFFFF)) + (hi << 17) - hi;
    }
    uint32_t r = (uint32_t)mag;
    uint32_t d = r - QNTT;
    r = d + (QNTT & -(d >> 31));
    uint32_t neg_r = (QNTT - r) & (uint32_t)-(r != 0u);
    return (r & (uint32_t)~sign) | (neg_r & (uint32_t)sign);
}

static uint32_t
yy_q1_norm32(int32_t x)
{
    if (x >= 0) {
        uint32_t ux = (uint32_t)x;
        return ux < QNTT ? ux : ux - QNTT;
    }
    if (x > -(int32_t)QNTT) {
        return QNTT + (uint32_t)x;
    }
    int64_t r = (int64_t)x % (int64_t)QNTT;
    if (r < 0) {
        r += QNTT;
    }
    return (uint32_t)r;
}

static uint16_t
yy_q1_to_q(uint32_t x)
{
    int32_t sx = x > QNTT_HALF ? -(int32_t)(QNTT - x) : (int32_t)x;
    sx %= (int32_t)YUANYANG_Q;
    if (sx < 0) {
        sx += YUANYANG_Q;
    }
    return (uint16_t)sx;
}

void qntt_forward_partial(uint32_t *a, int logn)
{
    assert((unsigned)logn <= YUANYANG_LOGD && logn > 0);
    yy_ntt_forward(a, qntt_GMb, (unsigned)logn, QNTT, QNTT_Q0I);
}

void qntt_forward(uint32_t a[YUANYANG_D])
{
    qntt_forward_partial(a, YUANYANG_LOGD);
}

void qntt_inverse_partial(uint32_t *a, int modq, int logn)
{
    assert(logn >= 0 && (unsigned)logn <= YUANYANG_LOGD);
    unsigned n = 1u << logn;
    unsigned scale = (((uint64_t)QNTT_INV_N_MONTY)
        << (YUANYANG_LOGD - logn)) % QNTT;
    yy_ntt_inverse(a, qntt_iGMb, (unsigned)logn, QNTT, QNTT_Q0I, scale);
    for (unsigned i = 0; i < n; i++) {
        uint32_t x = a[i];
        a[i] = modq ? yy_q1_to_q(x) : (x > QNTT_HALF ? x - QNTT : x);
    }
}

void qntt_inverse(uint32_t a[YUANYANG_D], int modq)
{
    qntt_inverse_partial(a, modq, YUANYANG_LOGD);
}

void qntt_inverse_residue(uint32_t a[YUANYANG_D])
{
    yy_ntt_inverse(a, qntt_iGMb, YUANYANG_LOGD, QNTT, QNTT_Q0I,
        QNTT_INV_N_MONTY);
}

void qntt_encode_i64(uint32_t out[YUANYANG_D], const int64_t a[YUANYANG_D])
{
    for (unsigned i = 0; i < YUANYANG_D; i++) {
        out[i] = yy_q1_norm64(a[i]);
    }
}

void qntt_encode_i32(uint32_t out[YUANYANG_D], const int32_t a[YUANYANG_D])
{
    for (unsigned i = 0; i < YUANYANG_D; i++) {
        out[i] = yy_q1_norm32(a[i]);
    }
}

void qntt_center_i64(int64_t out[YUANYANG_D], const uint32_t a[YUANYANG_D])
{
    for (unsigned i = 0; i < YUANYANG_D; i++) {
        out[i] = a[i] > QNTT_HALF ? (int64_t)a[i] - QNTT : (int64_t)a[i];
    }
}

void qntt_to_montgomery(uint32_t a[YUANYANG_D])
{
    yy_ntt_scale(a, YUANYANG_D, QNTT_R2, QNTT, QNTT_Q0I);
}

void qntt_pointwise_mul_to_partial(
    uint32_t *out, const uint32_t *a, const uint32_t *b, int logn)
{
    unsigned n = 1u << (unsigned)logn;
    if (n >= 4) {
        yy_ntt_mul_normal(out, a, b, n, QNTT, QNTT_Q0I, QNTT_R2);
    } else {
        for (unsigned i = 0; i < n; i++) {
            out[i] = yy_q1_mont(yy_q1_mont(a[i], QNTT_R2), b[i]);
        }
    }
}

void qntt_pointwise_mul_to(uint32_t out[YUANYANG_D],
    const uint32_t a[YUANYANG_D], const uint32_t b[YUANYANG_D])
{
    qntt_pointwise_mul_to_partial(out, a, b, YUANYANG_LOGD);
}

void qntt_pointwise_muladd_to(uint32_t out[YUANYANG_D],
    const uint32_t a0[YUANYANG_D], const uint32_t b0[YUANYANG_D],
    const uint32_t a1[YUANYANG_D], const uint32_t b1[YUANYANG_D])
{
    for (unsigned i = 0; i < YUANYANG_D; i++) {
        uint32_t p0 = yy_q1_mont(yy_q1_mont(a0[i], QNTT_R2), b0[i]);
        uint32_t p1 = yy_q1_mont(yy_q1_mont(a1[i], QNTT_R2), b1[i]);
        out[i] = yy_q1_add(p0, p1);
    }
}

void qntt_pointwise_montgomery_mul_to(uint32_t out[YUANYANG_D],
    const uint32_t a[YUANYANG_D], const uint32_t b[YUANYANG_D])
{
    yy_ntt_mul(out, a, b, YUANYANG_D, QNTT, QNTT_Q0I);
}

void qntt_pointwise_montgomery_muladd_to(uint32_t out[YUANYANG_D],
    const uint32_t a0[YUANYANG_D], const uint32_t b0[YUANYANG_D],
    const uint32_t a1[YUANYANG_D], const uint32_t b1[YUANYANG_D])
{
    yy_ntt_muladd(out, a0, b0, a1, b1, YUANYANG_D, QNTT, QNTT_Q0I);
}

void qntt_pointwise_mul(uint32_t a[YUANYANG_D], const uint32_t b[YUANYANG_D])
{
    qntt_pointwise_mul_to_partial(a, a, b, YUANYANG_LOGD);
}

void qntt_mul(uint32_t a[YUANYANG_D], uint32_t b[YUANYANG_D])
{
    qntt_pointwise_mul(a, b);
    qntt_inverse(a, 1);
}

void qntt_mul_int_partial(uint32_t *a, uint32_t *b, int logn)
{
    qntt_pointwise_mul_to_partial(a, a, b, logn);
    qntt_inverse_partial(a, 0, logn);
}

void qntt_mul_int(uint32_t a[YUANYANG_D], uint32_t b[YUANYANG_D])
{
    qntt_mul_int_partial(a, b, YUANYANG_LOGD);
}

void yuanyang_mul_mod_xn_plus_1_ntt_big(uint16_t out[YUANYANG_D],
    const uint16_t h[YUANYANG_D], const int16_t s1[YUANYANG_D])
{
    alignas(64) uint32_t a[YUANYANG_D], b[YUANYANG_D];
    for (unsigned i = 0; i < YUANYANG_D; i++) {
        a[i] = yy_q1_norm32(yuanyang_center_lift_q(h[i]));
        b[i] = yy_q1_norm32((int32_t)s1[i]);
    }
    qntt_forward(a);
    qntt_forward(b);
    qntt_mul(a, b);
    for (unsigned i = 0; i < YUANYANG_D; i++) {
        out[i] = a[i];
    }
}
