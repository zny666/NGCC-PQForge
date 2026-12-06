#define ntt_forward pqf_bit_oracle_ntt_forward
#define ntt_inverse pqf_bit_oracle_ntt_inverse
#include "retained/BiT-128_ntt.inc"
#undef ntt_forward
#undef ntt_inverse
#include <arm_neon.h>
#if BIT_Q != 7681 || (BIT_N != 256 && BIT_N != 512)
#error "Registered BiT int16 transform contract required"
#endif
#define PQF_COMPONENTS 256
/* |a| <= 32768 and 0 <= z < 7681 imply the signed Montgomery
 * representative lies in [-q,q). One correction gives the exact
 * canonical result of the original unsigned-radix reduction. */
static inline int16x8_t pqf_bit_mont8(int16x8_t a,int16x8_t z)
{
    int16x8_t c=vmulq_n_s16(vmulq_s16(a,z),(int16_t)INVERSE_Q);
    int16x8_t t=vsubq_s16(vshrq_n_s16(vqdmulhq_s16(a,z),1),
                         vshrq_n_s16(vqdmulhq_n_s16(c,BIT_Q),1));
    return vaddq_s16(t,vandq_s16(vshrq_n_s16(t,15),vdupq_n_s16(BIT_Q)));
}
static inline int16x8_t pqf_bit_reduce8(int16x8_t a)
{
    int16x8_t q=vdupq_n_s16(BIT_Q),q2=vdupq_n_s16(2*BIT_Q);
    a=vsubq_s16(a,q2);
    a=vaddq_s16(a,vandq_s16(vshrq_n_s16(a,15),q2));
    a=vsubq_s16(a,q);
    return vaddq_s16(a,vandq_s16(vshrq_n_s16(a,15),q));
}
static inline void pqf_bit_load8(const int16_t *p,unsigned len,int16x8_t *u,int16x8_t *v)
{
    int16x8_t a=vld1q_s16(p),b=vld1q_s16(p+8);
    if(len==4) {
        *u=vcombine_s16(vget_low_s16(a),vget_low_s16(b));
        *v=vcombine_s16(vget_high_s16(a),vget_high_s16(b));
    } else if(len==2) {
        *u=vreinterpretq_s16_s32(vuzp1q_s32(vreinterpretq_s32_s16(a),vreinterpretq_s32_s16(b)));
        *v=vreinterpretq_s16_s32(vuzp2q_s32(vreinterpretq_s32_s16(a),vreinterpretq_s32_s16(b)));
    } else {*u=vuzp1q_s16(a,b);*v=vuzp2q_s16(a,b);}
}
static inline void pqf_bit_store8(int16_t *p,unsigned len,int16x8_t u,int16x8_t v)
{
    int16x8_t a,b;
    if(len==4) {
        a=vcombine_s16(vget_low_s16(u),vget_low_s16(v));
        b=vcombine_s16(vget_high_s16(u),vget_high_s16(v));
    } else if(len==2) {
        a=vreinterpretq_s16_s32(vzip1q_s32(vreinterpretq_s32_s16(u),vreinterpretq_s32_s16(v)));
        b=vreinterpretq_s16_s32(vzip2q_s32(vreinterpretq_s32_s16(u),vreinterpretq_s32_s16(v)));
    } else {a=vzip1q_s16(u,v);b=vzip2q_s16(u,v);}
    vst1q_s16(p,a);vst1q_s16(p+8,b);
}
static inline int16x8_t pqf_bit_twiddle8(const int16_t *table,unsigned k,unsigned len)
{
    int16_t z[8];
    for(unsigned i=0;i<8;++i)z[i]=table[k+i/len];
    return vld1q_s16(z);
}
void ntt_forward(int16_t a[BIT_N])
{
    unsigned layers=0,len=BIT_N;
    for(unsigned m=1;m<PQF_COMPONENTS;m<<=1) {
        len>>=1;++layers;
        int reduce=layers==3 || m==PQF_COMPONENTS/2;
        if(len>=8) {
            for(unsigned start=0;start<BIT_N;start+=2*len) {
                int16x8_t z=vdupq_n_s16(M[m+start/(2*len)]);
                for(unsigned j=start;j<start+len;j+=8) {
                    int16x8_t u=vld1q_s16(a+j),v=pqf_bit_mont8(vld1q_s16(a+j+len),z);
                    int16x8_t x=vaddq_s16(u,v),y=vaddq_s16(vsubq_s16(u,v),vdupq_n_s16(BIT_Q));
                    if(reduce){x=pqf_bit_reduce8(x);y=pqf_bit_reduce8(y);}
                    vst1q_s16(a+j,x);vst1q_s16(a+j+len,y);
                }
            }
        } else {
            for(unsigned start=0;start<BIT_N;start+=16) {
                int16x8_t u,v;pqf_bit_load8(a+start,len,&u,&v);
                int16x8_t z=pqf_bit_twiddle8(M,m+start/(2*len),len);
                v=pqf_bit_mont8(v,z);
                int16x8_t x=vaddq_s16(u,v),y=vaddq_s16(vsubq_s16(u,v),vdupq_n_s16(BIT_Q));
                if(reduce){x=pqf_bit_reduce8(x);y=pqf_bit_reduce8(y);}
                pqf_bit_store8(a+start,len,x,y);
            }
        }
        if(reduce)layers=0;
    }
}
void ntt_inverse(int16_t a[BIT_N])
{
    unsigned layers=0,len=BIT_N/PQF_COMPONENTS;
    for(unsigned m=PQF_COMPONENTS;m>1;m>>=1) {
        ++layers;int reduce=layers==2 && m>2;
        if(len>=8) {
            for(unsigned start=0;start<BIT_N;start+=2*len) {
                int16x8_t z=vdupq_n_s16(Mn[m/2+start/(2*len)]);
                for(unsigned j=start;j<start+len;j+=8) {
                    int16x8_t u=vld1q_s16(a+j),v=vld1q_s16(a+j+len);
                    int16x8_t x=vaddq_s16(u,v),y=vaddq_s16(vsubq_s16(u,v),vdupq_n_s16(2*BIT_Q));
                    y=pqf_bit_mont8(y,z);if(reduce)x=pqf_bit_reduce8(x);
                    if(m==2) {
                        x=pqf_bit_mont8(x,vdupq_n_s16(INVERSE_N_BETA));
                        y=pqf_bit_mont8(y,vdupq_n_s16(INVERSE_N_BETA));
                    }
                    vst1q_s16(a+j,x);vst1q_s16(a+j+len,y);
                }
            }
        } else {
            for(unsigned start=0;start<BIT_N;start+=16) {
                int16x8_t u,v;pqf_bit_load8(a+start,len,&u,&v);
                int16x8_t z=pqf_bit_twiddle8(Mn,m/2+start/(2*len),len);
                int16x8_t x=vaddq_s16(u,v),y=vaddq_s16(vsubq_s16(u,v),vdupq_n_s16(2*BIT_Q));
                y=pqf_bit_mont8(y,z);if(reduce)x=pqf_bit_reduce8(x);
                pqf_bit_store8(a+start,len,x,y);
            }
        }
        if(reduce)layers=0;len<<=1;
    }
}
