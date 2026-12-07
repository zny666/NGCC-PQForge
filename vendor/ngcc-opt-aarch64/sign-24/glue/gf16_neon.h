#include <arm_neon.h>

typedef struct { uint8x16x2_t nibble[4]; } pqf_gf16_map;
static inline void pqf_gf16_map_init(pqf_gf16_map *map, uint16_t factor)
{
    for (unsigned k = 0; k < 4; ++k) {
        uint16_t basis[4], values[16];
        for (unsigned bit = 0; bit < 4; ++bit) {
            basis[bit] = factor;
            factor = (uint16_t)((factor << 1) ^ ((factor >> 15) ? 0x2d : 0));
        }
        values[0] = 0;
        for (unsigned i = 1; i < 16; ++i)
            values[i] = values[i & (i-1)] ^ basis[__builtin_ctz(i)];
        map->nibble[k].val[0] = vreinterpretq_u8_u16(vld1q_u16(values));
        map->nibble[k].val[1] = vreinterpretq_u8_u16(vld1q_u16(values+8));
    }
}
static inline uint16x8_t pqf_gf16_lookup(uint16x8_t a, const pqf_gf16_map *map)
{
    uint8x16_t out = vdupq_n_u8(0);
    for (unsigned k = 0; k < 4; ++k) {
        uint16x8_t nibble = vandq_u16(a, vdupq_n_u16(15));
        uint16x8_t indices = vaddq_u16(vmulq_n_u16(nibble, 0x0202), vdupq_n_u16(0x0100));
        out = veorq_u8(out, vqtbl2q_u8(map->nibble[k], vreinterpretq_u8_u16(indices)));
        a = vshrq_n_u16(a, 4);
    }
    return vreinterpretq_u16_u8(out);
}

/* Eight independent polynomial products modulo x^16+x^5+x^3+x^2+1. */
static inline uint16x8_t pqf_gf16x8(uint16x8_t a, uint16x8_t b)
{
    poly8x8_t al = vreinterpret_p8_u8(vmovn_u16(a));
    poly8x8_t ah = vreinterpret_p8_u8(vshrn_n_u16(a, 8));
    poly8x8_t bl = vreinterpret_p8_u8(vmovn_u16(b));
    poly8x8_t bh = vreinterpret_p8_u8(vshrn_n_u16(b, 8));
    uint16x8_t ll = vreinterpretq_u16_p16(vmull_p8(al, bl));
    uint16x8_t hh = vreinterpretq_u16_p16(vmull_p8(ah, bh));
    uint16x8_t cross = veorq_u16(vreinterpretq_u16_p16(vmull_p8(al, bh)),
                               vreinterpretq_u16_p16(vmull_p8(ah, bl)));
    uint16x8_t lo = veorq_u16(ll, vshlq_n_u16(cross, 8));
    uint16x8_t hi = veorq_u16(hh, vshrq_n_u16(cross, 8));
    uint16x8_t carry = veorq_u16(vshrq_n_u16(hi, 14),
                       veorq_u16(vshrq_n_u16(hi, 13), vshrq_n_u16(hi, 11)));
    lo = veorq_u16(lo, hi);
    lo = veorq_u16(lo, vshlq_n_u16(hi, 2));
    lo = veorq_u16(lo, vshlq_n_u16(hi, 3));
    lo = veorq_u16(lo, vshlq_n_u16(hi, 5));
    lo = veorq_u16(lo, carry);
    lo = veorq_u16(lo, vshlq_n_u16(carry, 2));
    lo = veorq_u16(lo, vshlq_n_u16(carry, 3));
    return veorq_u16(lo, vshlq_n_u16(carry, 5));
}
