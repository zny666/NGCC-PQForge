#define ntt pqf_nev_oracle_ntt
#define invntt pqf_nev_oracle_invntt
#include "retained/ntt.inc"
#undef ntt
#undef invntt
/* Exact NEV butterflies: inverse differences narrow before fqmul. */
#include <arm_neon.h>
#if (PARAM_Q != 769 && PARAM_Q != 1409 && PARAM_Q != 3329) || \
    (NTT_DIM != 64 && NTT_DIM != 128) || PARAMS < 1 || PARAMS > 12
#error "Only registered NEV parameter contracts are supported"
#endif
#if PARAM_Q == 769
#define PQF_SHIFT 24
#define PQF_SCALE 655
#elif PARAM_Q == 1409
#define PQF_SHIFT 25
#define PQF_SCALE 1012
#else
#define PQF_SHIFT 26
#define PQF_SCALE 1441
#endif

static inline int16x8_t pqf_nev_mont8(int16x8_t a, int16x8_t z)
{
    int16x8_t low = vmulq_s16(a, z);
    int16x8_t correction = vmulq_n_s16(low, (int16_t)QINV);
    int16x8_t high = vshrq_n_s16(vqdmulhq_s16(a, z), 1);
    int16x8_t chigh = vshrq_n_s16(vqdmulhq_n_s16(correction, PARAM_Q), 1);
    return vsubq_s16(high, chigh);
}

static inline int16x8_t pqf_nev_barrett8(int16x8_t a)
{
    const int16_t v = ((1 << PQF_SHIFT) + PARAM_Q / 2) / PARAM_Q;
    int32x4_t lo = vmull_n_s16(vget_low_s16(a), v);
    int32x4_t hi = vmull_high_n_s16(a, v);
    lo = vaddq_s32(lo, vdupq_n_s32(1 << (PQF_SHIFT-1)));
    hi = vaddq_s32(hi, vdupq_n_s32(1 << (PQF_SHIFT-1)));
    int16x8_t t = vcombine_s16(vmovn_s32(vshrq_n_s32(lo, PQF_SHIFT)),
                              vmovn_s32(vshrq_n_s32(hi, PQF_SHIFT)));
    return vmlsq_n_s16(a, t, PARAM_Q);
}

/* Sixteen contiguous coefficients form eight independent butterflies. */
static inline void pqf_nev_small_load(const int16_t *p, unsigned len,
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

static inline void pqf_nev_small_store(int16_t *p, unsigned len,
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

static inline int16x8_t pqf_nev_small_zeta(unsigned k, unsigned len, int inverse)
{
    int16_t z[8];
    for (unsigned i = 0; i < 8; ++i)
        z[i] = zetas[inverse ? k-1-i/len : k+i/len];
    return vld1q_s16(z);
}

void ntt(int16_t *a)
{
    unsigned k = 1;
    for (unsigned len = NTT_DIM/2; len >= 8; len >>= 1) {
        for (unsigned start = 0; start < NTT_DIM; start += 2*len) {
            int16x8_t z = vdupq_n_s16(zetas[k++]);
            for (unsigned j = start; j < start+len; j += 8) {
                int16x8_t u = vld1q_s16(a+j);
                int16x8_t t = pqf_nev_mont8(vld1q_s16(a+j+len), z);
                vst1q_s16(a+j, vaddq_s16(u,t));
                vst1q_s16(a+j+len, vsubq_s16(u,t));
            }
        }
    }
    for (unsigned len = 4; len; len >>= 1) {
        for (unsigned start = 0; start < NTT_DIM; start += 16) {
            int16x8_t u,v;
            pqf_nev_small_load(a+start,len,&u,&v);
            int16x8_t z = pqf_nev_small_zeta(k,len,0);
            k += 8/len;
            int16x8_t t = pqf_nev_mont8(v,z);
            int16x8_t x = vaddq_s16(u,t), y = vsubq_s16(u,t);
            if (len == 1) { x = pqf_nev_barrett8(x); y = pqf_nev_barrett8(y); }
            pqf_nev_small_store(a+start,len,x,y);
        }
    }
}

void invntt(int16_t *a)
{
    unsigned k = NTT_DIM;
    for (unsigned len = 1; len <= 4; len <<= 1) {
        for (unsigned start = 0; start < NTT_DIM; start += 16) {
            int16x8_t u,v;
            pqf_nev_small_load(a+start,len,&u,&v);
            int16x8_t z = pqf_nev_small_zeta(k,len,1);
            k -= 8/len;
            int16x8_t x = pqf_nev_barrett8(vaddq_s16(u,v));
            int16x8_t y = pqf_nev_mont8(vsubq_s16(v,u),z);
            pqf_nev_small_store(a+start,len,x,y);
        }
    }
    for (unsigned len = 8; len < NTT_DIM; len <<= 1) {
        for (unsigned start = 0; start < NTT_DIM; start += 2*len) {
            int16x8_t z = vdupq_n_s16(zetas[--k]);
            for (unsigned j = start; j < start+len; j += 8) {
                int16x8_t u = vld1q_s16(a+j), v = vld1q_s16(a+j+len);
                int16x8_t x = pqf_nev_barrett8(vaddq_s16(u,v));
                int16x8_t y = pqf_nev_mont8(vsubq_s16(v,u),z);
                if (len == NTT_DIM/2) {
                    x = pqf_nev_mont8(x,vdupq_n_s16(PQF_SCALE));
                    y = pqf_nev_mont8(y,vdupq_n_s16(PQF_SCALE));
                }
                vst1q_s16(a+j,x);
                vst1q_s16(a+j+len,y);
            }
        }
    }
}
