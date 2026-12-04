/* Batched ICCS pseudoXOF for the seed-expansion helpers. */
#include <stdint.h>
#include <string.h>
#include "xof.h"

int pqf_pseudoXOF_multi(unsigned long long outbits, const unsigned char *msgs,
                        unsigned msg_stride, unsigned long long bits, unsigned n,
                        unsigned char *out, unsigned out_stride);

int pqf_pseudoXOF_multi(unsigned long long outbits, const unsigned char *msgs,
                        unsigned msg_stride, unsigned long long bits, unsigned n,
                        unsigned char *out, unsigned out_stride)
{
    uint32_t prefix[8] = {0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                         0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    unsigned long long full = bits / 512;
    unsigned rem = bits % 512;
    unsigned count = (rem + 32 + 65 + 511) / 512;
    unsigned hashes = (outbits + 255) / 256;
    if (!hashes || !n) return 0;
    unsigned shift = rem % 8;
    /* Prefix states after the common full blocks, one per message. */
    uint32_t pfx[n][8];
    unsigned char blocks[4][128];
    uint32_t words[16][4], state[8][4];
    for (unsigned k = 0; k < n; k += 4) {
        unsigned active = n - k < 4 ? n - k : 4;
        for (unsigned lane = 0; lane < 4; ++lane)
            for (unsigned w = 0; w < 8; ++w) state[w][lane] = prefix[w];
        for (unsigned b = 0; b < full; ++b) {
            for (unsigned lane = 0; lane < 4; ++lane) {
                unsigned src = k + (lane < active ? lane : 0);
                memcpy(blocks[lane], msgs + (size_t)src * msg_stride + b * 64, 64);
            }
            pqf_block_words4(words, blocks, 0);
            pqf_sm3_compress4(state, words);
        }
        for (unsigned lane = 0; lane < active; ++lane)
            for (unsigned w = 0; w < 8; ++w) pfx[k + lane][w] = state[w][lane];
    }
    unsigned total = n * hashes;
    uint32_t hi = (uint32_t)(((bits + 32) / 512 >> 32) << 9);
    uint32_t lo = (uint32_t)(bits + 32);
    for (unsigned t = 0; t < total; t += 4) {
        unsigned active = total - t < 4 ? total - t : 4;
        unsigned char tails[4][128], digests[4][32];
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned idx = t + (lane < active ? lane : 0);
            unsigned m = idx / hashes, h = idx % hashes;
            unsigned char *p = tails[lane];
            memset(p, 0, count * 64);
            const unsigned char *msg = msgs + (size_t)m * msg_stride + full * 64;
            if (rem) memcpy(p, msg, (rem + 7) / 8);
            if (shift) p[rem / 8] &= 0xff << (8 - shift);
            uint32_t counter = h + 1;
            if (!shift) {
                for (unsigned k2 = 0; k2 < 4; ++k2)
                    p[rem / 8 + k2] = counter >> (24 - 8*k2);
            } else {
                for (unsigned k2 = 0; k2 < 4; ++k2) {
                    unsigned char byte = counter >> (24 - 8*k2);
                    p[rem / 8 + k2] |= byte >> shift;
                    p[rem / 8 + k2 + 1] = byte << (8 - shift);
                }
            }
            p[(rem + 32) / 8] |= 1 << (7 - (rem + 32) % 8);
            for (unsigned k2 = 0; k2 < 4; ++k2) {
                p[count*64 - 8 + k2] = hi >> (24 - 8*k2);
                p[count*64 - 4 + k2] = lo >> (24 - 8*k2);
            }
            for (unsigned w = 0; w < 8; ++w) state[w][lane] = pfx[m][w];
        }
        for (unsigned b = 0; b < count; ++b) {
            pqf_block_words4(words, tails, b);
            pqf_sm3_compress4(state, words);
        }
        pqf_digest4(digests, state);
        for (unsigned lane = 0; lane < active; ++lane) {
            unsigned idx = t + lane;
            memcpy(out + (size_t)(idx / hashes) * out_stride + (size_t)(idx % hashes) * 32,
                   digests[lane], 32);
        }
    }
    return 0;
}