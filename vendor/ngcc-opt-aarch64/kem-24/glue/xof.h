/* ICCS bit-string XOF glue. The original helper include retains its notice. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#if defined(__aarch64__)
#include <arm_neon.h>
#define PQF_XOF_NEON 1
#endif

void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

/* Build the four transposed message words of one block with vector loads,
 * byte reversal and a 4x4 word transpose instead of per-byte assembly. */
static void pqf_block_words4(uint32_t words[16][4], const unsigned char tails[4][128],
                             unsigned block)
{
#if defined(PQF_XOF_NEON)
    const uint8_t *p[4] = {tails[0] + block * 64, tails[1] + block * 64,
                           tails[2] + block * 64, tails[3] + block * 64};
    for (unsigned g = 0; g < 4; ++g) {
        uint8x16_t a = vrev32q_u8(vld1q_u8(p[0] + 16 * g));
        uint8x16_t b = vrev32q_u8(vld1q_u8(p[1] + 16 * g));
        uint8x16_t c = vrev32q_u8(vld1q_u8(p[2] + 16 * g));
        uint8x16_t d = vrev32q_u8(vld1q_u8(p[3] + 16 * g));
        uint32x4_t ac0 = vzip1q_u32(vreinterpretq_u32_u8(a), vreinterpretq_u32_u8(c));
        uint32x4_t ac1 = vzip2q_u32(vreinterpretq_u32_u8(a), vreinterpretq_u32_u8(c));
        uint32x4_t bd0 = vzip1q_u32(vreinterpretq_u32_u8(b), vreinterpretq_u32_u8(d));
        uint32x4_t bd1 = vzip2q_u32(vreinterpretq_u32_u8(b), vreinterpretq_u32_u8(d));
        vst1q_u32(&words[4 * g + 0][0], vzip1q_u32(ac0, bd0));
        vst1q_u32(&words[4 * g + 1][0], vzip2q_u32(ac0, bd0));
        vst1q_u32(&words[4 * g + 2][0], vzip1q_u32(ac1, bd1));
        vst1q_u32(&words[4 * g + 3][0], vzip2q_u32(ac1, bd1));
    }
#else
    for (unsigned k = 0; k < 16; ++k)
        for (unsigned lane = 0; lane < 4; ++lane) {
            const unsigned char *p = tails[lane] + block * 64 + k * 4;
            words[k][lane] = (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16
                           | (uint32_t)p[2] << 8 | p[3];
        }
#endif
}

/* Expand the transposed state back to the four big-endian digests. */
static void pqf_digest4(unsigned char output[4][32], const uint32_t state[8][4])
{
#if defined(PQF_XOF_NEON)
    for (unsigned g = 0; g < 2; ++g) {
        uint32x4_t a = vld1q_u32(&state[4 * g + 0][0]);
        uint32x4_t b = vld1q_u32(&state[4 * g + 1][0]);
        uint32x4_t c = vld1q_u32(&state[4 * g + 2][0]);
        uint32x4_t d = vld1q_u32(&state[4 * g + 3][0]);
        uint32x4_t ac0 = vzip1q_u32(a, c), ac1 = vzip2q_u32(a, c);
        uint32x4_t bd0 = vzip1q_u32(b, d), bd1 = vzip2q_u32(b, d);
        vst1q_u8(output[0] + 16 * g, vrev32q_u8(vreinterpretq_u8_u32(vzip1q_u32(ac0, bd0))));
        vst1q_u8(output[1] + 16 * g, vrev32q_u8(vreinterpretq_u8_u32(vzip2q_u32(ac0, bd0))));
        vst1q_u8(output[2] + 16 * g, vrev32q_u8(vreinterpretq_u8_u32(vzip1q_u32(ac1, bd1))));
        vst1q_u8(output[3] + 16 * g, vrev32q_u8(vreinterpretq_u8_u32(vzip2q_u32(ac1, bd1))));
    }
#else
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned k = 0; k < 8; ++k)
            for (unsigned byte = 0; byte < 4; ++byte)
                output[lane][k * 4 + byte] = state[k][lane] >> (24 - 8 * byte);
#endif
}

static void pqf_tail_hash4(const unsigned char tails[4][128], unsigned count,
                          const uint32_t prefix[8], unsigned char output[4][32])
{
    uint32_t state[8][4], words[16][4];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 4; ++lane) state[k][lane] = prefix[k];
    for (unsigned block = 0; block < count; ++block) {
        pqf_block_words4(words, tails, block);
        pqf_sm3_compress4(state, words);
    }
    pqf_digest4(output, state);
}

static int pqf_pseudoXOF(unsigned long long outbits, const unsigned char *msg,
                         unsigned long long bits, unsigned char *out)
{
    uint32_t prefix[8] = {0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                         0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    unsigned long long full = bits / 512;
    unsigned rem = bits % 512;
    unsigned count = (rem + 32 + 65 + 511) / 512;
    unsigned long long hashes = (outbits + 255) / 256;
    if (hashes && full)
        pqf_sm3_compress(prefix, msg, full);
    unsigned char tail[128] = {0};
    if (hashes && rem) memcpy(tail, msg + full * 64, (rem + 7) / 8);
    unsigned shift = rem % 8;
    if (shift) tail[rem / 8] &= 0xff << (8 - shift);
    /* Stack staging keeps the safe input/output aliasing contract of the
     * reference, which hashed into a heap buffer before copying out. */
    unsigned char result[(hashes ? hashes : 1) * 32];
    for (unsigned long long base = 0; base < hashes; base += 4) {
        unsigned char tails[4][128];
        unsigned char digests[4][32];
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned char *p = tails[lane];
            memcpy(p, tail, count * 64);
            uint32_t counter = (uint32_t)(base + lane + 1);
            /* Byte-wise append also covers all seven partial-bit offsets. */
            if (!shift) {
                for (unsigned k = 0; k < 4; ++k)
                    p[rem / 8 + k] = counter >> (24 - 8*k);
            } else {
                for (unsigned k = 0; k < 4; ++k) {
                    unsigned char byte = counter >> (24 - 8*k);
                    p[rem / 8 + k] |= byte >> shift;
                    p[rem / 8 + k + 1] = byte << (8 - shift);
                }
            }
            p[(rem+32)/8] |= 1 << (7 - (rem+32)%8);
            /* Match ICCS's two PUT32 length expressions exactly. */
            uint32_t hi = (uint32_t)(((bits + 32) / 512 >> 32) << 9);
            uint32_t lo = (uint32_t)(bits + 32);
            for (unsigned k = 0; k < 4; ++k) {
                p[count*64-8+k] = hi >> (24-8*k);
                p[count*64-4+k] = lo >> (24-8*k);
            }
        }
        unsigned active = hashes-base < 4 ? (unsigned)(hashes-base) : 4;
        if (active == 1) {
            uint32_t single[8];
            memcpy(single, prefix, sizeof(single));
            pqf_sm3_compress(single, tails[0], count);
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    digests[0][k*4+byte] = single[k] >> (24-8*byte);
        } else {
            pqf_tail_hash4(tails, count, prefix, digests);
        }
        memcpy(result+base*32, digests, active*32);
    }
    if (outbits) memcpy(out, result, (outbits + 7) / 8);
    if (outbits % 8) out[outbits/8] &= 0xff << (8 - outbits%8);
    return 0;
}