#ifndef CHINITH_BALLET_H
#define CHINITH_BALLET_H
#include <arm_neon.h>
#include <stdint.h>
#include <string.h>

#define CHINITH_BROL(x, n) vxarq_u64((x), vdupq_n_u64(0), 64-(n))
#define CHINITH_BXROL(x, y, n) vxarq_u64((x), (y), 64-(n))
static inline uint64_t chinith_bload(const uint8_t *p)
{
    uint64_t x;
    memcpy(&x, p, 8);
    return x;
}

/* Four independent key schedules and encryptions; lane order is unchanged.
 * Each key is expanded exactly once, including the SM4 tight 0xa5 extension. */
static void chinith_ballet_streams4(const uint8_t *keys, size_t key_stride,
    const uint8_t *iv, uint32_t tweak, int varying_tweak, uint8_t *const output[4],
    size_t outlen, unsigned seclvl, unsigned count,
    uint32_t second_tweak, uint8_t *const second_output[4], size_t second_len)
{
    uint64x2_t rk[RoundBallet256256 / 2][2][4];
    uint8_t expanded[4][32], counters[4][32] = {{0}};
    for (unsigned lane = 0; lane < 4; ++lane) {
        const unsigned source = lane < count ? lane : 0;
        const uint8_t *key = keys + source * key_stride;
        memcpy(expanded[lane], key, seclvl / 8);
        if (seclvl == 128)
            for (unsigned i = 0; i < 16; ++i) expanded[lane][16+i] = key[i] ^ 0xa5;
        memcpy(counters[lane], iv, IV_SIZE);
        uint32_t upper;
        memcpy(&upper, counters[lane] + IV_SIZE - 4, 4);
        upper += tweak + (varying_tweak ? source : 0);
        memcpy(counters[lane] + IV_SIZE - 4, &upper, 4);
    }
    for (unsigned bank = 0; bank < 2; ++bank) {
        uint64_t words[4][2];
        for (unsigned lane = 0; lane < 2; ++lane)
            for (unsigned k = 0; k < 4; ++k)
                words[k][lane] = __builtin_bswap64(chinith_bload(expanded[bank*2+lane]+k*8));
        uint64x2_t k0 = vld1q_u64(words[1]), k1 = vld1q_u64(words[0]);
        uint64x2_t k2 = vld1q_u64(words[3]), k3 = vld1q_u64(words[2]);
        for (unsigned i = 0; i < RoundBallet256256 / 2; ++i) {
            rk[i][bank][0] = k0;
            rk[i][bank][1] = k1;
            k0 = veorq_u64(k0, veorq_u64(
                vsriq_n_u64(vshlq_n_u64(k2, 3), k3, 61),
                vsriq_n_u64(vshlq_n_u64(k2, 5), k3, 59)));
            k0 = veorq_u64(k0, vdupq_n_u64(2*i));
            k1 = veorq_u64(k1, veorq_u64(
                vsriq_n_u64(vshlq_n_u64(k3, 3), k2, 61),
                vsriq_n_u64(vshlq_n_u64(k3, 5), k2, 59)));
            /* k1 uses the old k2/k3; k0's update does not affect it. */
            rk[i][bank][2] = k2;
            rk[i][bank][3] = k3;
            k2 = veorq_u64(k2, veorq_u64(
                vsriq_n_u64(vshlq_n_u64(k0, 3), k1, 61),
                vsriq_n_u64(vshlq_n_u64(k0, 5), k1, 59)));
            k2 = veorq_u64(k2, vdupq_n_u64(2*i+1));
            k3 = veorq_u64(k3, veorq_u64(
                vsriq_n_u64(vshlq_n_u64(k1, 3), k0, 61),
                vsriq_n_u64(vshlq_n_u64(k1, 5), k0, 59)));
        }
    }
    for (unsigned stream = 0; stream < (second_output ? 2u : 1u); ++stream) {
    uint8_t *const *dest = stream ? second_output : output;
    size_t length = stream ? second_len : outlen;
    if (stream) {
        memset(counters, 0, sizeof(counters));
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(counters[lane], iv, IV_SIZE);
            uint32_t upper;
            memcpy(&upper, counters[lane]+IV_SIZE-4, 4);
            upper += second_tweak;
            memcpy(counters[lane]+IV_SIZE-4, &upper, 4);
        }
    }
    for (size_t block = 0; block * 32 < length; ++block) {
        uint64x2_t a[2], b[2], c[2], d[2];
        for (unsigned bank = 0; bank < 2; ++bank) {
            uint64_t words[4][2];
            for (unsigned lane = 0; lane < 2; ++lane)
                for (unsigned k = 0; k < 4; ++k)
                    words[k][lane] = __builtin_bswap64(chinith_bload(counters[bank*2+lane]+k*8));
            a[bank] = vld1q_u64(words[0]); b[bank] = vld1q_u64(words[1]);
            c[bank] = vld1q_u64(words[2]); d[bank] = vld1q_u64(words[3]);
        }
        for (unsigned i = 0; i < RoundBallet256256 / 2; ++i) {
            for (unsigned bank = 0; bank < 2; ++bank) {
                uint64x2_t t9 = CHINITH_BXROL(b[bank], c[bank], 9);
                uint64x2_t t14 = CHINITH_BXROL(b[bank], c[bank], 14);
                b[bank] = CHINITH_BXROL(b[bank], rk[i][bank][1], 6);
                c[bank] = veorq_u64(c[bank], rk[i][bank][0]);
                a[bank] = vaddq_u64(CHINITH_BROL(a[bank], 6), t9);
                d[bank] = vaddq_u64(CHINITH_BROL(d[bank], 15), t14);
                t9 = CHINITH_BXROL(a[bank], d[bank], 9);
                t14 = CHINITH_BXROL(a[bank], d[bank], 14);
                b[bank] = vaddq_u64(b[bank], t9);
                d[bank] = veorq_u64(d[bank], rk[i][bank][2]);
                a[bank] = veorq_u64(a[bank], rk[i][bank][3]);
                c[bank] = vaddq_u64(CHINITH_BROL(c[bank], 15), t14);
            }
        }
        for (unsigned bank = 0; bank < 2; ++bank) {
            uint64_t words[4][2];
            vst1q_u64(words[0], b[bank]); vst1q_u64(words[1], a[bank]);
            vst1q_u64(words[2], d[bank]); vst1q_u64(words[3], c[bank]);
            for (unsigned lane = 0; lane < 2 && bank*2+lane < count; ++lane) {
                uint8_t result[32];
                for (unsigned k = 0; k < 4; ++k) {
                    uint64_t x = __builtin_bswap64(words[k][lane]);
                    memcpy(result+k*8, &x, 8);
                }
                size_t bytes = length - block*32;
                if (bytes > 32) bytes = 32;
                if (dest[bank*2+lane])
                    memcpy(dest[bank*2+lane]+block*32, result, bytes);
            }
        }
        for (unsigned lane = 0; lane < 4; ++lane) {
            uint32_t counter;
            memcpy(&counter, counters[lane], 4);
            ++counter;
            memcpy(counters[lane], &counter, 4);
        }
    }
    }
}
static inline void chinith_ballet_batch4(const uint8_t *keys, size_t key_stride,
    const uint8_t *iv, uint32_t tweak, int varying_tweak, uint8_t *const output[4],
    size_t outlen, unsigned seclvl, unsigned count)
{
    chinith_ballet_streams4(keys, key_stride, iv, tweak, varying_tweak, output,
                           outlen, seclvl, count, 0, NULL, 0);
}
#undef CHINITH_BROL
#undef CHINITH_BXROL
#endif
