#ifndef PQF_OPS_DRNG_BATCH_H
#define PQF_OPS_DRNG_BATCH_H
#include <stdint.h>
#include <string.h>
void pqf_ops_sm3_compress4(uint32_t [8][4], const uint32_t [16][4]);

/* Hashgen's 440-bit BE counter, with final masking/state update left in C.
 * Called only when m>=4. No allocations and no changes to DRNG failures. */
static void pqf_ops_hashgen(unsigned char data[55], unsigned long long m,
                            unsigned long long bytes, unsigned char *out)
{
    const uint32_t iv[8] = {0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
                           0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e};
    for (unsigned long long base = 0; base < m; base += 4) {
        uint32_t state[8][4], words[16][4];
        unsigned char tails[4][64] = {{0}};
        unsigned active = m - base < 4 ? (unsigned)(m - base) : 4;
        for (unsigned lane = 0; lane < active; ++lane) {
            memcpy(tails[lane], data, 55);
            tails[lane][55] = 0x80;
            tails[lane][62] = 1;
            tails[lane][63] = 0xb8;
            for (unsigned k = 55; k; --k)
                if (++data[k - 1]) break;
        }
        for (unsigned lane = 0; lane < 4; ++lane) {
            for (unsigned k = 0; k < 8; ++k) state[k][lane] = iv[k];
            for (unsigned k = 0; k < 16; ++k) {
                const unsigned char *p = tails[lane] + k * 4;
                words[k][lane] = (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16
                                | (uint32_t)p[2] << 8 | p[3];
            }
        }
        pqf_ops_sm3_compress4(state, words);
        for (unsigned lane = 0; lane < active; ++lane)
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte) {
                    unsigned long long pos = (base + lane) * 32 + k * 4 + byte;
                    if (pos < bytes) out[pos] = state[k][lane] >> (24 - 8 * byte);
                }
    }
}
#endif
