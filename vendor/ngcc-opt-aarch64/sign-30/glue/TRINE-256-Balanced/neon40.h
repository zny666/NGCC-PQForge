#include <stdint.h>

#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
#include <arm_neon.h>
_Static_assert(sizeof(Fq) == sizeof(uint16_t), "TRINE Fq ABI");

/* Fixed-length validation: no early exit on a noncanonical element. */
static int pqf_canonical(const Fq *p, size_t length)
{
    unsigned bad = 0;
    for (size_t i = 0; i < length; ++i)
        bad |= (unsigned)(p[i] > 4092);
    return bad == 0;
}

static int pqf_overlap(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x <= y ? y - x < an : x - y < bn;
}

/* Input <= 40*4092^2. Three folds give <=4098; one subtraction suffices. */
static uint32x4_t pqf_reduce4(uint32x4_t x)
{
    const uint32x4_t mask = vdupq_n_u32(4095);
    const uint32x4_t q = vdupq_n_u32(4093);
    for (unsigned i = 0; i < 3; ++i) {
        uint32x4_t h = vshrq_n_u32(x, 12);
        x = vaddq_u32(vandq_u32(x, mask),
                      vaddq_u32(h, vaddq_u32(h, h)));
    }
    return vsubq_u32(x, vandq_u32(vcgeq_u32(x, q), q));
}

static void pqf_store8(Fq *out, uint32x4_t lo, uint32x4_t hi)
{
    vst1q_u16(out, vcombine_u16(vmovn_u32(pqf_reduce4(lo)),
                               vmovn_u32(pqf_reduce4(hi))));
}
/* Fused checks stage every result until all input lanes are known canonical.
 * Unsigned speculative sums may wrap for invalid inputs; they are discarded
 * before the byte-identical scalar fallback reads the original operands. */
#endif

void pmod_mat_mul(Fq *C, const Fq *A, const Fq *B, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && pqf_canonical(A, 1600) && pqf_canonical(B, 1600)) {
        Fq tmp[1600];
        for (int r = 0; r < 40; ++r) {
            uint32x4_t lo[5], hi[5];
            #pragma unroll
            for (int j = 0; j < 5; ++j)
                lo[j] = hi[j] = vdupq_n_u32(0);
            for (int k = 0; k < 40; ++k) {
                uint16x4_t a = vdup_n_u16(A[r * 40 + k]);
                #pragma unroll
                for (int j = 0; j < 5; ++j) {
                    uint16x8_t b = vld1q_u16(B + k * 40 + j * 8);
                    lo[j] = vmlal_u16(lo[j], vget_low_u16(b), a);
                    hi[j] = vmlal_u16(hi[j], vget_high_u16(b), a);
                }
            }
            #pragma unroll
            for (int j = 0; j < 5; ++j)
                pqf_store8(tmp + r * 40 + j * 8, lo[j], hi[j]);
        }
        memcpy(C, tmp, sizeof(tmp));
        return;
    }
#endif
    pqf_scalar_mul(C, A, B, n);
}

void pmod_mat_vec_mul(Fq *out, const Fq *A, const Fq *v, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && pqf_canonical(v, 40)) {
        Fq tmp[40];
        uint16x8_t bad = vdupq_n_u16(0);
        for (int r = 0; r < 40; ++r) {
            uint32x4_t lo = vdupq_n_u32(0), hi = vdupq_n_u32(0);
            for (int c = 0; c < 40; c += 8) {
                uint16x8_t a = vld1q_u16(A + r * 40 + c);
                bad = vorrq_u16(bad, vcgtq_u16(a, vdupq_n_u16(4092)));
                uint16x8_t b = vld1q_u16(v + c);
                lo = vmlal_u16(lo, vget_low_u16(a), vget_low_u16(b));
                hi = vmlal_u16(hi, vget_high_u16(a), vget_high_u16(b));
            }
            uint32_t total = vaddvq_u32(vaddq_u32(lo, hi));
            tmp[r] = (Fq)vgetq_lane_u32(pqf_reduce4(vdupq_n_u32(total)), 0);
        }
        if (!vmaxvq_u16(bad)) {
            memcpy(out, tmp, sizeof(tmp));
            return;
        }
    }
#endif
    pqf_scalar_vec(out, A, v, n);
}

void pmod_mat_transpose_vec_mul(Fq *out, const Fq *A, const Fq *v, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && pqf_canonical(v, 40)) {
        Fq tmp[40];
        uint16x8_t bad = vdupq_n_u16(0);
        uint32x4_t lo[5], hi[5];
        #pragma unroll
        for (int j = 0; j < 5; ++j)
            lo[j] = hi[j] = vdupq_n_u32(0);
        for (int r = 0; r < 40; ++r) {
            uint16x4_t b = vdup_n_u16(v[r]);
            #pragma unroll
            for (int j = 0; j < 5; ++j) {
                uint16x8_t a = vld1q_u16(A + r * 40 + j * 8);
                bad = vorrq_u16(bad, vcgtq_u16(a, vdupq_n_u16(4092)));
                lo[j] = vmlal_u16(lo[j], vget_low_u16(a), b);
                hi[j] = vmlal_u16(hi[j], vget_high_u16(a), b);
            }
        }
        #pragma unroll
        for (int j = 0; j < 5; ++j)
            pqf_store8(tmp + j * 8, lo[j], hi[j]);
        if (!vmaxvq_u16(bad)) {
            memcpy(out, tmp, sizeof(tmp));
            return;
        }
    }
#endif
    pqf_scalar_transpose_vec(out, A, v, n);
}

void pmod_mat_linear_combination(Fq *out, const Fq *matrices,
                                 const Fq *coeffs, int count, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && count == 40
        && !pqf_overlap(out, 3200, matrices, 128000)
        && !pqf_overlap(out, 3200, coeffs, 80)
        && pqf_canonical(coeffs, 40)) {
        Fq tmp[1600];
        uint16x8_t bad = vdupq_n_u16(0);
        for (int pos = 0; pos < 1600; pos += 80) {
            uint32x4_t lo[10], hi[10];
            #pragma unroll
            for (int j = 0; j < 10; ++j)
                lo[j] = hi[j] = vdupq_n_u32(0);
            for (int i = 0; i < 40; ++i) {
                uint16x4_t b = vdup_n_u16(coeffs[i]);
                #pragma unroll
                for (int j = 0; j < 10; ++j) {
                    uint16x8_t a = vld1q_u16(matrices + i * 1600 + pos + j * 8);
                    bad = vorrq_u16(bad, vcgtq_u16(a, vdupq_n_u16(4092)));
                    lo[j] = vmlal_u16(lo[j], vget_low_u16(a), b);
                    hi[j] = vmlal_u16(hi[j], vget_high_u16(a), b);
                }
            }
            #pragma unroll
            for (int j = 0; j < 10; ++j)
                pqf_store8(tmp + pos + j * 8, lo[j], hi[j]);
        }
        if (!vmaxvq_u16(bad)) {
            memcpy(out, tmp, sizeof(tmp));
            return;
        }
    }
#endif
    pqf_scalar_combination(out, matrices, coeffs, count, n);
}
