#define poly_ntt pqf_cretake_oracle_poly_ntt
#define poly_ntt_mq pqf_cretake_oracle_poly_ntt_mq
#define poly_intt pqf_cretake_oracle_poly_intt
#include "retained/ZEN_128/ntt.inc"
#undef poly_ntt
#undef poly_ntt_mq
#undef poly_intt
#include <arm_neon.h>
#if ZEN_Q != 769 || (ZEN_N != 512 && ZEN_N != 1024 && ZEN_N != 2048)
#error "Only registered ZEN contracts are supported"
#endif
#define PQF_BASE (ZEN_N / 128)
/* The public twiddle factors and scales are below 769, so signed
 * doubling-high multiplication cannot saturate for any int16 input. */
static inline int16x8_t pqf_zen_mont8(int16x8_t a, int16x8_t z)
{
    int16x8_t low=vmulq_s16(a,z);
    int16x8_t c=vmulq_n_s16(low,(int16_t)QINV);
    return vsubq_s16(vshrq_n_s16(vqdmulhq_s16(a,z),1),
                    vshrq_n_s16(vqdmulhq_n_s16(c,ZEN_Q),1));
}
static inline void pqf_zen_load4(const int16_t *p,int16x8_t *u,int16x8_t *v)
{
    int16x8_t a=vld1q_s16(p),b=vld1q_s16(p+8);
    *u=vcombine_s16(vget_low_s16(a),vget_low_s16(b));
    *v=vcombine_s16(vget_high_s16(a),vget_high_s16(b));
}
static inline void pqf_zen_store4(int16_t *p,int16x8_t u,int16x8_t v)
{
    vst1q_s16(p,vcombine_s16(vget_low_s16(u),vget_low_s16(v)));
    vst1q_s16(p+8,vcombine_s16(vget_high_s16(u),vget_high_s16(v)));
}
void poly_ntt(int16_t *a)
{
    unsigned k=1;
    for(unsigned len=ZEN_N/2;len>=8;len>>=1) {
        for(unsigned start=0;start<ZEN_N;start+=2*len) {
            int16x8_t z=vdupq_n_s16(f[k++]);
            for(unsigned j=start;j<start+len;j+=8) {
                int16x8_t u=vld1q_s16(a+j),t=pqf_zen_mont8(vld1q_s16(a+j+len),z);
                vst1q_s16(a+j,vaddq_s16(u,t));
                vst1q_s16(a+j+len,vsubq_s16(u,t));
            }
        }
        if(len==PQF_BASE)break;
    }
#if PQF_BASE == 4
    for(unsigned start=0;start<ZEN_N;start+=16) {
        int16x8_t u,v;
        pqf_zen_load4(a+start,&u,&v);
        int16x8_t z=vcombine_s16(vdup_n_s16(f[k]),vdup_n_s16(f[k+1]));
        k+=2;
        int16x8_t t=pqf_zen_mont8(v,z);
        pqf_zen_store4(a+start,vaddq_s16(u,t),vsubq_s16(u,t));
    }
#endif
}
void poly_ntt_mq(int16_t *a)
{
    poly_ntt(a);
    for(unsigned j=0;j<ZEN_N;j+=8) {
        int16x8_t t=pqf_zen_mont8(vld1q_s16(a+j),vdupq_n_s16(171));
        vst1q_s16(a+j,vaddq_s16(t,vandq_s16(vshrq_n_s16(t,15),vdupq_n_s16(ZEN_Q))));
    }
}
void poly_intt(int16_t *a)
{
    unsigned k=0;
#if PQF_BASE == 4
    for(unsigned start=0;start<ZEN_N;start+=16) {
        int16x8_t u,v;
        pqf_zen_load4(a+start,&u,&v);
        int16x8_t z=vcombine_s16(vdup_n_s16(fn[k]),vdup_n_s16(fn[k+1]));
        k+=2;
        pqf_zen_store4(a+start,vaddq_s16(u,v),pqf_zen_mont8(vsubq_s16(u,v),z));
    }
#endif
    for(unsigned len=PQF_BASE<8?8:PQF_BASE;len<ZEN_N/2;len<<=1) {
        for(unsigned start=0;start<ZEN_N;start+=2*len) {
            int16x8_t z=vdupq_n_s16(fn[k++]);
            for(unsigned j=start;j<start+len;j+=8) {
                int16x8_t u=vld1q_s16(a+j),v=vld1q_s16(a+j+len);
                vst1q_s16(a+j,vaddq_s16(u,v));
                vst1q_s16(a+j+len,pqf_zen_mont8(vsubq_s16(u,v),z));
            }
        }
    }
    int16x8_t scale=vdupq_n_s16(fn[127]),z=vdupq_n_s16(fn[k]);
    for(unsigned j=0;j<ZEN_N/2;j+=8) {
        int16x8_t u=vld1q_s16(a+j),v=vld1q_s16(a+j+ZEN_N/2);
        vst1q_s16(a+j,pqf_zen_mont8(vaddq_s16(u,v),scale));
        vst1q_s16(a+j+ZEN_N/2,pqf_zen_mont8(pqf_zen_mont8(vsubq_s16(u,v),z),scale));
    }
}
