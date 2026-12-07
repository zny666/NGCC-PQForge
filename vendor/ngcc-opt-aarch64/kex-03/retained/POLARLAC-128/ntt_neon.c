#include "ntt.inc"
#include <arm_neon.h>
static inline int16x8_t pqf_cp_mont(int16x8_t a,int16_t z,int16_t qi,int16_t q) {
    int16x8_t zz=vdupq_n_s16(z),u=vmulq_s16(vmulq_s16(a,zz),vdupq_n_s16(qi));
    int32x4_t lo=vmlsl_s16(vmull_s16(vget_low_s16(a),vget_low_s16(zz)),vget_low_s16(u),vdup_n_s16(q));
    int32x4_t hi=vmlsl_s16(vmull_high_s16(a,zz),vget_high_s16(u),vdup_n_s16(q));
    return vcombine_s16(vshrn_n_s32(lo,16),vshrn_n_s32(hi,16));
}
static void pqf_cp_transform(int16_t *a,int inverse,int conjugate) {
    const int16_t *table=conjugate?(inverse?con_ntt_fn_769:con_ntt_f_769):(inverse?fn:f);
    int16_t qi=conjugate?-767:QINV,q=conjugate?CONJ_NTT_Q:RL_KEM_Q;
    int base=RL_KEM_N/128,k=inverse?0:1;
    for(int len=inverse?base:RL_KEM_N/2;
        inverse?len<=RL_KEM_N/2:len>=base;
        len=inverse?len*2:len/2) {
        for(int start=0;start<RL_KEM_N;start+=2*len) {
            int16_t z=table[k++];int j=start,end=start+len;
            for(;j+8<=end;j+=8) {
                int16x8_t u=vld1q_s16(a+j),v=vld1q_s16(a+j+len);
                if(inverse) {
                    vst1q_s16(a+j,vaddq_s16(u,v));
                    vst1q_s16(a+j+len,pqf_cp_mont(vsubq_s16(u,v),z,qi,q));
                } else {
                    v=pqf_cp_mont(v,z,qi,q);
                    vst1q_s16(a+j,vaddq_s16(u,v));vst1q_s16(a+j+len,vsubq_s16(u,v));
                }
            }
            for(;j<end;j++) {
                int16_t u=a[j],v=a[j+len];
                if(inverse) {
                    a[j]=(int16_t)(u+v);a[j+len]=(int16_t)(u-v);
                    a[j+len]=conjugate?con_fqmul_769(z,a[j+len]):fqmul(z,a[j+len]);
                } else {
                    v=conjugate?con_fqmul_769(z,v):fqmul(z,v);
                    a[j]=(int16_t)(u+v);a[j+len]=(int16_t)(u-v);
                }
            }
        }
    }
    if(inverse) for(int j=0;j<RL_KEM_N;j+=8)
        vst1q_s16(a+j,pqf_cp_mont(vld1q_s16(a+j),table[127],qi,q));
}
void mq_poly_ntt(int16_t *a) { pqf_cp_transform(a,0,0); }
void mq_poly_intt(int16_t *a) { pqf_cp_transform(a,1,0); }
void con_poly_ntt(int16_t *a) { pqf_cp_transform(a,0,1); }
void con_poly_intt(int16_t *a) { pqf_cp_transform(a,1,1); }
