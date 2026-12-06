#include "poly.h"
#include "reduce.h"
#undef poly_pointwise_montgomery
#define poly_pointwise_montgomery pqf_compass_reference_pointwise
#undef poly_uniform
#define poly_uniform pqf_compass_reference_uniform
#define rej_uniform pqf_compass_reference_rej_uniform
#include "poly_reference.inc"
#undef rej_uniform
#include <arm_neon.h>

static unsigned int rej_uniform(int32_t *a,unsigned int len,const uint8_t *buf,unsigned int buflen)
{
    unsigned ctr=0,pos=0;
    const uint32_t mask=Q==2081281?0x1fffff:0x7fffff;
    while (len-ctr>=8 && buflen-pos>=24) {
        uint8x8x3_t bytes=vld3_u8(buf+pos);
        uint16x8_t low=vmovl_u8(bytes.val[0]), mid=vmovl_u8(bytes.val[1]), high=vmovl_u8(bytes.val[2]);
        uint32x4_t a0=vsliq_n_u32(vmovl_u16(vget_low_u16(low)),vmovl_u16(vget_low_u16(mid)),8);
        uint32x4_t a1=vsliq_n_u32(vmovl_u16(vget_high_u16(low)),vmovl_u16(vget_high_u16(mid)),8);
        a0=vandq_u32(vsliq_n_u32(a0,vmovl_u16(vget_low_u16(high)),16),vdupq_n_u32(mask));
        a1=vandq_u32(vsliq_n_u32(a1,vmovl_u16(vget_high_u16(high)),16),vdupq_n_u32(mask));
        if (vmaxvq_u32(vmaxq_u32(a0,a1))<Q) {
            vst1q_s32(a+ctr,vreinterpretq_s32_u32(a0));
            vst1q_s32(a+ctr+4,vreinterpretq_s32_u32(a1));
            ctr+=8;
        } else {
            uint32_t values[8];
            vst1q_u32(values,a0);vst1q_u32(values+4,a1);
            for(unsigned i=0;i<8;++i)if(values[i]<Q)a[ctr++]=(int32_t)values[i];
        }
        pos+=24;
    }
    while(ctr<len && buflen-pos>=3) {
        uint32_t t=(buf[pos]|((uint32_t)buf[pos+1]<<8)|((uint32_t)buf[pos+2]<<16))&mask;
        pos+=3;
        if(t<Q)a[ctr++]=(int32_t)t;
    }
    return ctr;
}

#undef poly_uniform
#define poly_uniform COMPASS_SIG_NAMESPACE(poly_uniform)
#undef poly_pointwise_montgomery
#define poly_pointwise_montgomery COMPASS_SIG_NAMESPACE(poly_pointwise_montgomery)

void pqf_compass_pointwise(int32_t *, const int32_t *, const int32_t *,
                           unsigned long, uint32_t, uint32_t);

void poly_pointwise_montgomery(poly *c, const poly *a, const poly *b)
{
    pqf_compass_pointwise(c->coeffs, a->coeffs, b->coeffs, N, Q, QINV);
}

#include "matrix_stream.h"
void poly_uniform(poly *a,
                  const uint8_t seed[SEEDBYTES],
                  uint16_t nonce)
{
  unsigned int i, ctr, off;
  unsigned int buflen = POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES;
  uint8_t buf[POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES + 2];
  pqf_sig_matrix_stream state;

  pqf_sig_matrix_init(&state, seed, nonce);
  pqf_sig_matrix_squeeze(buf, POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES, &state);

  ctr = rej_uniform(a->coeffs, N, buf, buflen);

  while(ctr < N) {
    off = buflen % 3;
    for(i = 0; i < off; ++i)
      buf[i] = buf[buflen - off + i];

    pqf_sig_matrix_squeeze(buf + off, STREAM128_BLOCKBYTES, &state);
    buflen = STREAM128_BLOCKBYTES + off;
    ctr += rej_uniform(a->coeffs + ctr, N - ctr, buf, buflen);
  }
}
