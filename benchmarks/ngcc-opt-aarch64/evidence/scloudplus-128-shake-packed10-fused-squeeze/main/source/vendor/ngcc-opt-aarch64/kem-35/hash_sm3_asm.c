/* Keep all original hash/sampler contracts; specialize only public A rows. */
#define sm3_bounded_xof8_a_rows pqf_scloud_unused_scalar_rows8
#include "hash_sm3_portable.c"
#undef sm3_bounded_xof8_a_rows
#include <arm_neon.h>

void pqf_scloud_sm3x4(uint32_t state[8][4], const uint32_t w[68][4],
                      const uint32_t constants[64]);

static uint32x4_t rol15(uint32x4_t x)
{ return vorrq_u32(vshlq_n_u32(x, 15), vshrq_n_u32(x, 17)); }
static uint32x4_t rol23(uint32x4_t x)
{ return vorrq_u32(vshlq_n_u32(x, 23), vshrq_n_u32(x, 9)); }

int sm3_bounded_xof8_a_rows(uint8_t *out[8], size_t outlen,
                            const uint8_t *seed, uint32_t row_start)
{
    static const uint32_t iv[8] = {0x7380166f, 0x4914b2b9, 0x172442d7,
        0xda8a0600, 0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e};
    uint32_t constants[64];
    uint32x4_t initial[16], schedule[68];
    uint32_t state[8][4];
    for (unsigned j = 0; j < 64; ++j) {
        uint32_t t = j < 16 ? 0x79cc4519 : 0x7a879d8a;
        unsigned r = j & 31;
        constants[j] = (t << r) | (t >> ((32 - r) & 31));
    }
    for (unsigned j = 0; j < 4; ++j) {
        uint32_t word = ((uint32_t)seed[4*j] << 24) |
            ((uint32_t)seed[4*j+1] << 16) |
            ((uint32_t)seed[4*j+2] << 8) | seed[4*j+3];
        initial[j] = vdupq_n_u32(word);
    }
    initial[6] = vdupq_n_u32(0x80000000);
    for (unsigned j = 7; j < 15; ++j)
        initial[j] = vdupq_n_u32(0);
    initial[15] = vdupq_n_u32(24 * 8);
    for (unsigned group = 0; group < 8; group += 4) {
        uint32_t rows[4];
        for (unsigned lane = 0; lane < 4; ++lane)
            rows[lane] = __builtin_bswap32(row_start + group + lane);
        initial[4] = vld1q_u32(rows);
        uint32_t counter = 1;
        for (size_t pos = 0; pos < outlen; pos += 32, ++counter) {
            initial[5] = vdupq_n_u32(counter);
            memcpy(schedule, initial, sizeof(initial));
            for (unsigned j = 16; j < 68; ++j) {
                uint32x4_t x = veorq_u32(veorq_u32(schedule[j-16], schedule[j-9]),
                                         rol15(schedule[j-3]));
                uint32x4_t p1 = veorq_u32(veorq_u32(x, rol15(x)), rol23(x));
                uint32x4_t r7 = vorrq_u32(vshlq_n_u32(schedule[j-13], 7),
                                          vshrq_n_u32(schedule[j-13], 25));
                schedule[j] = veorq_u32(veorq_u32(p1, r7), schedule[j-6]);
            }
            for (unsigned j = 0; j < 8; ++j)
                vst1q_u32(state[j], vdupq_n_u32(iv[j]));
            pqf_scloud_sm3x4(state, (const uint32_t (*)[4])schedule, constants);
            size_t take = outlen - pos < 32 ? outlen - pos : 32;
            for (unsigned lane = 0; lane < 4; ++lane)
                for (size_t j = 0; j < take; ++j)
                    out[group+lane][pos+j] = (uint8_t)(state[j/4][lane] >> (24 - 8*(j%4)));
        }
    }
    return 0;
}
