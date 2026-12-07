#ifndef CHINITH_UBLOCK_ROUND_H
#define CHINITH_UBLOCK_ROUND_H
#include <arm_neon.h>

static inline uint8x16_t chinith_ublock_sub(uint8x16_t x)
{
    static const uint8_t s[16] = {7,4,9,12,11,10,13,8,15,14,1,6,0,3,2,5};
    const uint8x16_t table = vld1q_u8(s);
    return vorrq_u8(vqtbl1q_u8(table, vandq_u8(x, vdupq_n_u8(15))),
                     vshlq_n_u8(vqtbl1q_u8(table, vshrq_n_u8(x, 4)), 4));
}
#define CHINITH_ROL(x, n) vorrq_u32(vshlq_n_u32((x), (n)), vshrq_n_u32((x), 32-(n)))
static inline void chinith_ublock_round(uint32_t x0[4], uint32_t x1[4],
                                        const uint32_t rk[8])
{
    uint32x4_t a = veorq_u32(vld1q_u32(x0), vld1q_u32(rk));
    uint32x4_t b = veorq_u32(vld1q_u32(x1), vld1q_u32(rk+4));
    a = vreinterpretq_u32_u8(chinith_ublock_sub(vreinterpretq_u8_u32(a)));
    b = vreinterpretq_u32_u8(chinith_ublock_sub(vreinterpretq_u8_u32(b)));
    b = veorq_u32(b, a);
    a = veorq_u32(a, CHINITH_ROL(b, 4));
    b = veorq_u32(b, CHINITH_ROL(a, 8));
    a = veorq_u32(a, CHINITH_ROL(b, 8));
    b = veorq_u32(b, CHINITH_ROL(a, 20));
    a = veorq_u32(a, b);
    uint32_t out0[4], out1[4];
    vst1q_u32(out0, a);
    vst1q_u32(out1, b);
    ublock_perm_PL(x0, out0);
    ublock_perm_PR(x1, out1);
}
#undef CHINITH_ROL
#endif
