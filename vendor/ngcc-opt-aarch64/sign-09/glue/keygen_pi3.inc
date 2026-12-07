/* SPDX-License-Identifier: MIT
 * Fixed DOVE256 keygen shapes: cache T^t across all Pi3, and B_k across
 * successive k2 values. Accumulate both matrix products before one store. */
#define gf256v_set_zero dove_pi3_reference_set_zero
#include "blas_neon.h"
#undef gf256v_set_zero

#define DOVE_PI3_TABLE_VECTORS ((size_t)DOVE_O * DOVE_V * 2)

static void dove_pi3_prepare(uint8x16_t *tabs, const gf256_matrix_t *a)
{
    for (size_t i=0;i<DOVE_O;i+=8)
        for (size_t x=0;x<DOVE_V;++x)
            for (unsigned r=0;r<8;++r) {
                size_t pos=(i/8)*(DOVE_V*16)+x*16+2*r;
                dove_tabs(tabs+pos,tabs+pos+1,a->data[(i+r)*DOVE_V+x]);
            }
}

static void dove_pi3_pair(gf256_matrix_t *out,
    const uint8x16_t *left1, const gf256_matrix_t *right1,
    const uint8x16_t *left2, const gf256_matrix_t *right2)
{
    for (size_t i=0;i<DOVE_O;i+=8)
        for (size_t j=0;j<DOVE_O;j+=32) {
            uint8x16_t acc[8][2];
            for (unsigned r=0;r<8;++r)
                acc[r][0]=acc[r][1]=vdupq_n_u8(0);
            const uint8x16_t *t1=left1+(i/8)*(DOVE_V*16);
            const uint8x16_t *t2=left2+(i/8)*(DOVE_V*16);
            for (size_t x=0;x<DOVE_V;++x) {
                {
                    const uint8_t *src=right1->data+x*DOVE_O+j;
                    uint8x16_t a=vld1q_u8(src),b=vld1q_u8(src+16);
                    uint8x16_t al=vandq_u8(a,vdupq_n_u8(15)),ah=vshrq_n_u8(a,4);
                    uint8x16_t bl=vandq_u8(b,vdupq_n_u8(15)),bh=vshrq_n_u8(b,4);
                    for (unsigned r=0;r<8;++r) {
                        uint8x16_t lo=t1[16*x+2*r],hi=t1[16*x+2*r+1];
                        acc[r][0]=veorq_u8(acc[r][0],veorq_u8(vqtbl1q_u8(lo,al),vqtbl1q_u8(hi,ah)));
                        acc[r][1]=veorq_u8(acc[r][1],veorq_u8(vqtbl1q_u8(lo,bl),vqtbl1q_u8(hi,bh)));
                    }
                }
                {
                    const uint8_t *src=right2->data+x*DOVE_O+j;
                    uint8x16_t a=vld1q_u8(src),b=vld1q_u8(src+16);
                    uint8x16_t al=vandq_u8(a,vdupq_n_u8(15)),ah=vshrq_n_u8(a,4);
                    uint8x16_t bl=vandq_u8(b,vdupq_n_u8(15)),bh=vshrq_n_u8(b,4);
                    for (unsigned r=0;r<8;++r) {
                        uint8x16_t lo=t2[16*x+2*r],hi=t2[16*x+2*r+1];
                        acc[r][0]=veorq_u8(acc[r][0],veorq_u8(vqtbl1q_u8(lo,al),vqtbl1q_u8(hi,ah)));
                        acc[r][1]=veorq_u8(acc[r][1],veorq_u8(vqtbl1q_u8(lo,bl),vqtbl1q_u8(hi,bh)));
                    }
                }
            }
            for (unsigned r=0;r<8;++r) {
                vst1q_u8(out->data+(i+r)*DOVE_O+j,acc[r][0]);
                vst1q_u8(out->data+(i+r)*DOVE_O+j+16,acc[r][1]);
            }
        }
}
