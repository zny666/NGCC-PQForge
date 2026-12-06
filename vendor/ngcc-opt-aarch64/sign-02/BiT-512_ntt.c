#define ntt_forward pqf_bit_oracle_ntt_forward
#define ntt_inverse pqf_bit_oracle_ntt_inverse
#define ntt_inverse_raw pqf_bit_oracle_ntt_inverse_raw
#include "retained/BiT-512_ntt.inc"
#undef ntt_forward
#undef ntt_inverse
#undef ntt_inverse_raw
#include <arm_neon.h>
#if BIT_Q != 25601 || BIT_N != 1024
#error "Registered BiT-512 transform contract required"
#endif
/* Twiddles/scales are in [0,q). For any signed-int32 coefficient,
 * signed high-word reduction lies in [-q,q). Canonicalization matches
 * the submitted unsigned-radix reduction exactly. */
static inline int32x4_t pqf_bit_mont4(int32x4_t a,int32x4_t z)
{
    int32x4_t c=vmulq_n_s32(vmulq_s32(a,z),(int32_t)MONT_QINV);
    int32x4_t t=vsubq_s32(vshrq_n_s32(vqdmulhq_s32(a,z),1),
                         vshrq_n_s32(vqdmulhq_n_s32(c,BIT_Q),1));
    return vaddq_s32(t,vandq_s32(vshrq_n_s32(t,31),vdupq_n_s32(BIT_Q)));
}
static inline void pqf_bit32_load2(const int32_t *p,int32x4_t *u,int32x4_t *v)
{
    int32x4_t a=vld1q_s32(p),b=vld1q_s32(p+4);
    *u=vcombine_s32(vget_low_s32(a),vget_low_s32(b));
    *v=vcombine_s32(vget_high_s32(a),vget_high_s32(b));
}
static inline void pqf_bit32_store2(int32_t *p,int32x4_t u,int32x4_t v)
{
    vst1q_s32(p,vcombine_s32(vget_low_s32(u),vget_low_s32(v)));
    vst1q_s32(p+4,vcombine_s32(vget_high_s32(u),vget_high_s32(v)));
}
void ntt_forward(int32_t a[BIT_N])
{
    unsigned len=BIT_N;
    for(unsigned m=1;m<NTT_COMPONENTS;m<<=1) {
        len>>=1;
        if(len>=4) {
            for(unsigned start=0;start<BIT_N;start+=2*len) {
                int32x4_t z=vdupq_n_s32(ntt_roots[m+start/(2*len)]);
                for(unsigned j=start;j<start+len;j+=4) {
                    int32x4_t u=vld1q_s32(a+j),v=pqf_bit_mont4(vld1q_s32(a+j+len),z);
                    vst1q_s32(a+j,vaddq_s32(u,v));
                    vst1q_s32(a+j+len,vaddq_s32(vsubq_s32(u,v),vdupq_n_s32(BIT_Q)));
                }
            }
        } else {
            for(unsigned start=0;start<BIT_N;start+=8) {
                unsigned k=m+start/4;
                int32x4_t z=vcombine_s32(vdup_n_s32(ntt_roots[k]),vdup_n_s32(ntt_roots[k+1]));
                int32x4_t u,v;pqf_bit32_load2(a+start,&u,&v);v=pqf_bit_mont4(v,z);
                pqf_bit32_store2(a+start,vaddq_s32(u,v),vaddq_s32(vsubq_s32(u,v),vdupq_n_s32(BIT_Q)));
            }
        }
    }
}
static void pqf_bit_inverse32(int32_t a[BIT_N],int raw)
{
    if(!raw) {
        for(unsigned j=0;j<BIT_N;j+=4) {
            int32x4_t x=vld1q_s32(a+j);
            for(unsigned i=0;i<9;++i) {
                x=vsubq_s32(x,vdupq_n_s32(BIT_Q));
                x=vaddq_s32(x,vandq_s32(vshrq_n_s32(x,31),vdupq_n_s32(BIT_Q)));
            }
            vst1q_s32(a+j,x);
        }
    }
    unsigned len=BIT_N/NTT_COMPONENTS;
    for(unsigned m=NTT_COMPONENTS;m>1;m>>=1) {
        if(len>=4) {
            for(unsigned start=0;start<BIT_N;start+=2*len) {
                int32_t root=ntt_roots[m-1-start/(2*len)];root=root==0?0:BIT_Q-root;
                int32x4_t z=vdupq_n_s32(root);
                for(unsigned j=start;j<start+len;j+=4) {
                    int32x4_t u=vld1q_s32(a+j),v=vld1q_s32(a+j+len);
                    int32x4_t x=vaddq_s32(u,v),y=pqf_bit_mont4(vsubq_s32(u,v),z);
                    if(m==2) {
                        int32x4_t scale=vdupq_n_s32(raw?INVERSE_COMPONENTS_RAW:INVERSE_COMPONENTS_MONT);
                        x=pqf_bit_mont4(x,scale);y=pqf_bit_mont4(y,scale);
                    }
                    vst1q_s32(a+j,x);vst1q_s32(a+j+len,y);
                }
            }
        } else {
            for(unsigned start=0;start<BIT_N;start+=8) {
                unsigned k=m-1-start/4;
                int32_t z0=ntt_roots[k],z1=ntt_roots[k-1];
                int32x4_t z=vcombine_s32(vdup_n_s32(z0==0?0:BIT_Q-z0),vdup_n_s32(z1==0?0:BIT_Q-z1));
                int32x4_t u,v;pqf_bit32_load2(a+start,&u,&v);
                pqf_bit32_store2(a+start,vaddq_s32(u,v),pqf_bit_mont4(vsubq_s32(u,v),z));
            }
        }
        len<<=1;
    }
}
void ntt_inverse(int32_t a[BIT_N]){pqf_bit_inverse32(a,0);}
void ntt_inverse_raw(int32_t a[BIT_N]){pqf_bit_inverse32(a,1);}
