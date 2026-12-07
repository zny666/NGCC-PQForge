#include "ntt.inc"
#include <arm_neon.h>
#if BIT_N == 1024
#define PQF_BIT_LAST_M BIT_N
#define PQF_BIT_FIRST_T 1
#else
#define PQF_BIT_LAST_M (BIT_N/2)
#define PQF_BIT_FIRST_T 2
#endif
/* Each reduction retains the reference representative and narrowing boundary. */
static inline int32x4_t pqf_bit_reduce4(int32x4_t a) {
    a=vsubq_s32(a,vdupq_n_s32(BIT_Q));
    return vaddq_s32(a,vandq_s32(vshrq_n_s32(a,31),vdupq_n_s32(BIT_Q)));
}
#if BIT_N == 256
typedef int16_t pqf_bit_coeff;
static inline int32x4_t pqf_bit_load(const pqf_bit_coeff *a) { return vmovl_s16(vld1_s16(a)); }
static inline void pqf_bit_store(pqf_bit_coeff *a,int32x4_t x) { vst1_s16(a,vmovn_s32(x)); }
static inline int32x4_t pqf_bit_mont4(int32x4_t a,int32_t b) {
    int32x4_t p=vmulq_n_s32(a,b);
    uint32x4_t m=vandq_u32(vmulq_n_u32(vreinterpretq_u32_s32(p),(uint32_t)INVERSE_Q),vdupq_n_u32(65535));
    int32x4_t r=vsubq_s32(vshrq_n_s32(p,16),vreinterpretq_s32_u32(vshrq_n_u32(vmulq_n_u32(m,BIT_Q),16)));
    return vaddq_s32(r,vandq_s32(vshrq_n_s32(r,31),vdupq_n_s32(BIT_Q)));
}
#else
typedef int32_t pqf_bit_coeff;
static inline int32x4_t pqf_bit_load(const pqf_bit_coeff *a) { return vld1q_s32(a); }
static inline void pqf_bit_store(pqf_bit_coeff *a,int32x4_t x) { vst1q_s32(a,x); }
static inline int32x4_t pqf_bit_mont4(int32x4_t a,int32_t b) {
    int64x2_t lo=vmull_n_s32(vget_low_s32(a),b),hi=vmull_n_s32(vget_high_s32(a),b);
    uint32x4_t m=vmulq_n_u32(vreinterpretq_u32_s32(vcombine_s32(vmovn_s64(lo),vmovn_s64(hi))),(uint32_t)INVERSE_Q);
    lo=vsubq_s64(lo,vreinterpretq_s64_u64(vmull_n_u32(vget_low_u32(m),BIT_Q)));
    hi=vsubq_s64(hi,vreinterpretq_s64_u64(vmull_n_u32(vget_high_u32(m),BIT_Q)));
    int32x4_t r=vcombine_s32(vshrn_n_s64(lo,32),vshrn_n_s64(hi,32));
    return vaddq_s32(r,vandq_s32(vshrq_n_s32(r,31),vdupq_n_s32(BIT_Q)));
}
static int pqf_bit_noncanonical(const int32_t *a) {
    uint32x4_t bad=vdupq_n_u32(0);
    for(int i=0;i<BIT_N;i+=4) {
        uint32x4_t x=vreinterpretq_u32_s32(vld1q_s32(a+i));
        bad=vorrq_u32(bad,vcgeq_u32(x,vdupq_n_u32(BIT_Q)));
    }
    return vmaxvq_u32(bad)!=0;
}
#endif
void ntt_forward(pqf_bit_coeff a[BIT_N]) {
#if BIT_N != 256
    if(pqf_bit_noncanonical(a)) { pqf_cretake_oracle_ntt_forward(a);return; }
#endif
    for(int m=1,t=BIT_N/2;m<PQF_BIT_LAST_M;m*=2,t/=2)
        for(int i=0;i<m;i++) {
            int start=2*i*t,end=start+t,j=start;int32_t z=M[m+i];
            for(;j+4<=end;j+=4) {
                int32x4_t u=pqf_bit_load(a+j),v=pqf_bit_mont4(pqf_bit_load(a+j+t),z);
                pqf_bit_store(a+j,pqf_bit_reduce4(vaddq_s32(u,v)));
                pqf_bit_store(a+j+t,pqf_bit_reduce4(vaddq_s32(vsubq_s32(u,v),vdupq_n_s32(BIT_Q))));
            }
            for(;j<end;j++) {
                int32_t u=a[j],v=mul_mod(a[j+t],z);
                a[j]=reduce_modq((int64_t)u+v);a[j+t]=reduce_modq((int64_t)u-v+BIT_Q);
            }
        }
}
void ntt_inverse(pqf_bit_coeff a[BIT_N]) {
#if BIT_N != 256
    if(pqf_bit_noncanonical(a)) { pqf_cretake_oracle_ntt_inverse(a);return; }
#endif
    for(int m=PQF_BIT_LAST_M,t=PQF_BIT_FIRST_T;m>1;m/=2,t*=2)
        for(int i=0;i<m/2;i++) {
            int start=2*i*t,end=start+t,j=start;int32_t z=Mn[m/2+i];
            for(;j+4<=end;j+=4) {
                int32x4_t u=pqf_bit_load(a+j),v=pqf_bit_load(a+j+t);
                pqf_bit_store(a+j,pqf_bit_reduce4(vaddq_s32(u,v)));
                int32x4_t diff=pqf_bit_reduce4(vaddq_s32(vsubq_s32(u,v),vdupq_n_s32(BIT_Q)));
#if BIT_N == 256
                diff=vmovl_s16(vmovn_s32(diff));
#endif
                pqf_bit_store(a+j+t,pqf_bit_mont4(diff,z));
            }
            for(;j<end;j++) {
                int32_t u=a[j],v=a[j+t];a[j]=reduce_modq((int64_t)u+v);
                a[j+t]=mul_mod(reduce_modq((int64_t)u-v+BIT_Q),z);
            }
        }
    for(int i=0;i<BIT_N;i+=4) pqf_bit_store(a+i,pqf_bit_mont4(pqf_bit_load(a+i),INVERSE_N_BETA));
}
void ntt_montgomery_lift(pqf_bit_coeff a[BIT_N]) {
    for(int i=0;i<BIT_N;i+=4) pqf_bit_store(a+i,pqf_bit_mont4(pqf_bit_load(a+i),MONT_R2));
}
