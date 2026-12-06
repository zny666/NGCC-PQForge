#include "params.h"
#include <stdint.h>
#if PARAM_Q != 3329 || NTT_DIM != 128 || PARAMS < 1 || PARAMS > 3
#error "Only registered Aigis-Enc+ parameter contracts are supported"
#endif
#define ntt pqf_aigis_oracle_ntt
#define invntt pqf_aigis_oracle_invntt
#if PARAMS == 1
#include "retained/1_ntt.c"
#elif PARAMS == 2
#include "retained/2_ntt.c"
#else
#include "retained/3_ntt.c"
#endif
#undef ntt
#undef invntt
#include <arm_neon.h>
/* The preceding retained definitions provide the original tables/oracles. */

/* Exact signed radix-2^16 reduction. The table factors are in [-1664,1664],
 * so signed doubling-high products cannot saturate. Equal low words in
 * a*z and correction*q make the high-word subtraction exact. */
static inline int16x8_t pqf_enc_mont8(int16x8_t a, int16x8_t z)
{
    int16x8_t low = vmulq_s16(a, z);
    int16x8_t correction = vmulq_n_s16(low, (int16_t)62209);
    int16x8_t high = vshrq_n_s16(vqdmulhq_s16(a, z), 1);
    int16x8_t chigh = vshrq_n_s16(vqdmulhq_n_s16(correction, 3329), 1);
    return vsubq_s16(high, chigh);
}

/* Inverse differences are computed before signed-int16 narrowing, exactly
 * as in the submitted C. This also covers u-v outside [-32768,32767]. */
static inline int16x8_t pqf_enc_montdiff8(int16x8_t u, int16x8_t v, int16x8_t z)
{
    int32x4_t lo = vsubq_s32(vmull_s16(vget_low_s16(u), vget_low_s16(z)),
                            vmull_s16(vget_low_s16(v), vget_low_s16(z)));
    int32x4_t hi = vsubq_s32(vmull_high_s16(u, z), vmull_high_s16(v, z));
    int16x8_t low = vcombine_s16(vmovn_s32(lo), vmovn_s32(hi));
    int16x8_t correction = vmulq_n_s16(low, (int16_t)62209);
    lo = vmlsl_n_s16(lo, vget_low_s16(correction), 3329);
    hi = vmlsl_high_n_s16(hi, correction, 3329);
    return vcombine_s16(vshrn_n_s32(lo, 16), vshrn_n_s32(hi, 16));
}

static inline int16x8_t pqf_enc_barrett8(int16x8_t a)
{
    /* Rounding high multiply is exactly (a*9 + 16384) >> 15. */
    return vmlsq_n_s16(a, vqrdmulhq_n_s16(a, 9), 3329);
}

static inline void pqf_enc_small_load(const int16_t *p, unsigned len,
                                      int16x8_t *u, int16x8_t *v)
{
    int16x8_t a = vld1q_s16(p), b = vld1q_s16(p + 8);
    if (len == 4) {
        *u = vcombine_s16(vget_low_s16(a), vget_low_s16(b));
        *v = vcombine_s16(vget_high_s16(a), vget_high_s16(b));
    } else if (len == 2) {
        *u = vreinterpretq_s16_s32(vuzp1q_s32(vreinterpretq_s32_s16(a), vreinterpretq_s32_s16(b)));
        *v = vreinterpretq_s16_s32(vuzp2q_s32(vreinterpretq_s32_s16(a), vreinterpretq_s32_s16(b)));
    } else {
        *u = vuzp1q_s16(a, b);
        *v = vuzp2q_s16(a, b);
    }
}

static inline void pqf_enc_small_store(int16_t *p, unsigned len,
                                       int16x8_t u, int16x8_t v)
{
    int16x8_t a, b;
    if (len == 4) {
        a = vcombine_s16(vget_low_s16(u), vget_low_s16(v));
        b = vcombine_s16(vget_high_s16(u), vget_high_s16(v));
    } else if (len == 2) {
        a = vreinterpretq_s16_s32(vzip1q_s32(vreinterpretq_s32_s16(u), vreinterpretq_s32_s16(v)));
        b = vreinterpretq_s16_s32(vzip2q_s32(vreinterpretq_s32_s16(u), vreinterpretq_s32_s16(v)));
    } else {
        a = vzip1q_s16(u, v);
        b = vzip2q_s16(u, v);
    }
    vst1q_s16(p, a);
    vst1q_s16(p + 8, b);
}

static inline int16x8_t pqf_enc_small_zeta(const int16_t *p, unsigned len)
{
    if (len == 4) {
        return vcombine_s16(vdup_n_s16(p[0]), vdup_n_s16(p[1]));
    } else if (len == 2) {
        int16x4_t a = vld1_s16(p);
        int16x4x2_t z = vzip_s16(a, a);
        return vcombine_s16(z.val[0], z.val[1]);
    }
    return vld1q_s16(p);
}

void ntt(int16_t *a)
{
    unsigned k = 1;
    for (unsigned len = 64; len >= 8; len >>= 1) {
        for (unsigned start = 0; start < 128; start += 2*len) {
            int16x8_t z = vdupq_n_s16(zetas[k++]);
            for (unsigned j = start; j < start + len; j += 8) {
                int16x8_t u = vld1q_s16(a+j), t = pqf_enc_mont8(vld1q_s16(a+j+len), z);
                vst1q_s16(a+j, vaddq_s16(u,t));
                vst1q_s16(a+j+len, vsubq_s16(u,t));
            }
        }
    }
    for (unsigned len = 4; len; len >>= 1) {
        for (unsigned start = 0; start < 128; start += 16) {
            int16x8_t u, v;
            pqf_enc_small_load(a+start, len, &u, &v);
            int16x8_t z = pqf_enc_small_zeta(zetas+k, len);
            k += 8/len;
            int16x8_t t = pqf_enc_mont8(v,z);
            int16x8_t x = vaddq_s16(u,t), y = vsubq_s16(u,t);
            if (len == 1) { x = pqf_enc_barrett8(x); y = pqf_enc_barrett8(y); }
            pqf_enc_small_store(a+start, len, x, y);
        }
    }
}

void invntt(int16_t *a)
{
    unsigned k = 0;
    for (unsigned len = 1; len <= 4; len <<= 1) {
        for (unsigned start = 0; start < 128; start += 16) {
            int16x8_t u, v;
            pqf_enc_small_load(a+start, len, &u, &v);
            int16x8_t z = pqf_enc_small_zeta(zetas_inv+k, len);
            k += 8/len;
            int16x8_t x = vaddq_s16(u,v), y = pqf_enc_montdiff8(u,v,z);
            if (len == 4) x = pqf_enc_barrett8(x);
            pqf_enc_small_store(a+start, len, x, y);
        }
    }
    for (unsigned len = 8; len <= 64; len <<= 1) {
        for (unsigned start = 0; start < 128; start += 2*len) {
            int16x8_t z = vdupq_n_s16(zetas_inv[k++]);
            for (unsigned j = start; j < start + len; j += 8) {
                int16x8_t u = vld1q_s16(a+j), v = vld1q_s16(a+j+len);
                int16x8_t x = vaddq_s16(u,v), y = pqf_enc_montdiff8(u,v,z);
                if (len == 32) x = pqf_enc_barrett8(x);
                if (len == 64) x = pqf_enc_mont8(x,vdupq_n_s16(512));
                vst1q_s16(a+j,x);
                vst1q_s16(a+j+len,y);
            }
        }
    }
}
