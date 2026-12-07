#include <arm_neon.h>
#include <stdint.h>
#include <string.h>

/* Preserve exact selector order and partial-output behavior on overflow.
 * A block containing a low-zero coefficient follows the original scalar path. */
int poly_compress(uint8_t *code_c,const int16_t *c)
{
    uint8_t *selector=code_c+RL_KEM_N;
    uint16_t candidates=0;
    memset(selector,0,PK_ZERO_SELECTOR_BYTES);
    for(int base=0;base<RL_KEM_N;base+=16) {
        uint8x16_t low=vcombine_u8(vmovn_u16(vreinterpretq_u16_s16(vld1q_s16(c+base))),
                                   vmovn_u16(vreinterpretq_u16_s16(vld1q_s16(c+base+8))));
        if(vmaxvq_u8(vceqq_u8(low,vdupq_n_u8(0)))==0) {
            vst1q_u8(code_c+base,low);
        } else {
            for(int j=0;j<16;++j) {
                int i=base+j;uint8_t value=(uint8_t)c[i];
                code_c[i]=value;
                if(value==0) {
                    if(candidates>=PK_ZERO_SELECTOR_BITS)return -1;
                    selector[candidates>>3]|=(uint8_t)((c[i]>>8)<<(candidates&7U));
                    ++candidates;
                }
            }
        }
    }
    return 0;
}

void poly_decompress(int16_t *c,const uint8_t *code_c)
{
    const uint8_t *selector=code_c+RL_KEM_N;
    uint16_t candidates=0;
    for(int base=0;base<RL_KEM_N;base+=16) {
        uint8x16_t low=vld1q_u8(code_c+base);
        if(vmaxvq_u8(vceqq_u8(low,vdupq_n_u8(0)))==0) {
            vst1q_s16(c+base,vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(low))));
            vst1q_s16(c+base+8,vreinterpretq_s16_u16(vmovl_u8(vget_high_u8(low))));
        } else {
            for(int j=0;j<16;++j) {
                int i=base+j;uint16_t val=code_c[i];
                if(val==0) {
                    if(candidates<PK_ZERO_SELECTOR_BITS)
                        val|=(uint16_t)(((selector[candidates>>3]>>(candidates&7U))&1U)<<8);
                    ++candidates;
                }
                c[i]=(int16_t)val;
            }
        }
    }
}
