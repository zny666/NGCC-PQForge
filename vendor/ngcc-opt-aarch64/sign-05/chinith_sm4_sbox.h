#ifndef CHINITH_SM4_SBOX_H
#define CHINITH_SM4_SBOX_H
#include <arm_neon.h>
#include <stdint.h>

/* Linear isomorphism from the submitted 0x1f5 field to AES's 0x11b field,
 * composed with the two SM4 affine maps. All indices select register bytes. */
static inline uint32_t chinith_sm4_sub_word(uint32_t word)
{
    static const uint8_t pre_lo[16] = {
        0x00,0x8c,0x30,0xbc,0x85,0x09,0xb5,0x39,0x9f,0x13,0xaf,0x23,0x1a,0x96,0x2a,0xa6};
    static const uint8_t pre_hi[16] = {
        0x00,0xdc,0x2e,0xf2,0xc5,0x19,0xeb,0x37,0x08,0xd4,0x26,0xfa,0xcd,0x11,0xe3,0x3f};
    static const uint8_t post_lo[16] = {
        0x00,0xb8,0xca,0x72,0x3e,0x86,0xf4,0x4c,0x67,0xdf,0xad,0x15,0x59,0xe1,0x93,0x2b};
    static const uint8_t post_hi[16] = {
        0x00,0xe0,0x50,0xb0,0x9d,0x7d,0xcd,0x2d,0xc0,0x20,0x90,0x70,0x5d,0xbd,0x0d,0xed};
    const uint8x16_t mask = vdupq_n_u8(15);
    /* Equal columns make AESE's ShiftRows permutation an identity. */
    uint8x16_t x = vreinterpretq_u8_u32(vdupq_n_u32(word));
    x = veorq_u8(vqtbl1q_u8(vld1q_u8(pre_lo), vandq_u8(x, mask)),
                  vqtbl1q_u8(vld1q_u8(pre_hi), vshrq_n_u8(x, 4)));
    x = vaeseq_u8(veorq_u8(x, vdupq_n_u8(0x3e)), vdupq_n_u8(0));
    x = veorq_u8(vqtbl1q_u8(vld1q_u8(post_lo), vandq_u8(x, mask)),
                  vqtbl1q_u8(vld1q_u8(post_hi), vshrq_n_u8(x, 4)));
    x = veorq_u8(x, vdupq_n_u8(0x6c));
    return vgetq_lane_u32(vreinterpretq_u32_u8(x), 0);
}
#endif
