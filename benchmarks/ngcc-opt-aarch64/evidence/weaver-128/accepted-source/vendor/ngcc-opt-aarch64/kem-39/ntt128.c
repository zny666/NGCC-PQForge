#include <arm_neon.h>
#include "ntt.h"

#if WEAVER_N != 128
#error "This overlay is specific to WeaverKEM-128"
#endif

/* Retain the frozen tables, inverse transform and basemul implementation. */
void pqf_weaver128_scalar_ntt(int16_t r[128]) __attribute__((visibility("hidden")));
#undef ntt
#define ntt pqf_weaver128_scalar_ntt
#include "../../ngcc/kem-39/Implementations/Reference_Implementation/WeaverKEM-128/ntt.c"
#undef ntt

static inline int16x8_t mulmont8(int16x8_t a, int16x8_t b)
{
    int16x8_t t = vmulq_s16(vmulq_s16(a, b), vdupq_n_s16(QINV));
    int32x4_t lo = vmlsl_n_s16(vmull_s16(vget_low_s16(a), vget_low_s16(b)),
                             vget_low_s16(t), WEAVER_Q);
    int32x4_t hi = vmlsl_n_s16(vmull_s16(vget_high_s16(a), vget_high_s16(b)),
                             vget_high_s16(t), WEAVER_Q);
    return vcombine_s16(vshrn_n_s32(lo, 16), vshrn_n_s32(hi, 16));
}

void WEAVER_NAMESPACE(_ntt)(int16_t r[128])
{
    unsigned int k = 1;
    for (unsigned int len = 64; len != 0; len >>= 1) {
        for (unsigned int start = 0; start < 128; start += 2 * len) {
            int16_t zeta = zetas[k++];
            if (len >= 8) {
                int16x8_t z = vdupq_n_s16(zeta);
                for (unsigned int j = start; j < start + len; j += 8) {
                    int16x8_t a = vld1q_s16(r + j);
                    int16x8_t t = mulmont8(z, vld1q_s16(r + j + len));
                    vst1q_s16(r + j + len, vsubq_s16(a, t));
                    vst1q_s16(r + j, vaddq_s16(a, t));
                }
            } else {
                for (unsigned int j = start; j < start + len; ++j) {
                    int32_t p = (int32_t)zeta * r[j + len];
                    int16_t u = (int16_t)p * QINV;
                    int16_t t = (p - (int32_t)u * WEAVER_Q) >> 16;
                    int16_t a = r[j];
                    r[j + len] = a - t;
                    r[j] = a + t;
                }
            }
        }
    }
}
