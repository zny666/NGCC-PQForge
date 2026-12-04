#ifndef PQF_OPS_HASH_BATCH_H
#define PQF_OPS_HASH_BATCH_H
#include <stdint.h>
#include <string.h>
void pqf_ops_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_ops_sm3_compress4(uint32_t [8][4], const uint32_t [16][4]);

/* Only byte-aligned input takes this path. The target's partial-bit append
 * expressions and allocation/failure paths remain in auxfunc_asm.c. */
static void pqf_ops_xof_blocks(const unsigned char *msg, unsigned long long bits,
                               unsigned long long outbits, unsigned char *result)
{
    uint32_t prefix[8] = {0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
                         0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e};
    unsigned long long hashes = (outbits + 255) / 256;
    if (!hashes) return;
    unsigned long long full = bits / 512;
    unsigned rem = bits % 512;
    unsigned blocks = rem + 32 <= 447 ? 1 : 2;
    if (full) pqf_ops_sm3_compress(prefix, msg, full);
    unsigned char tail[128] = {0};
    if (rem) memcpy(tail, msg + full * 64, rem / 8);
    /* Keep the source's unusual high-length expression. */
    uint32_t hi = (uint32_t)(((bits + 32) / 512 >> 32) << 9);
    uint32_t lo = (uint32_t)(bits + 32);
    for (unsigned k = 0; k < 4; ++k) {
        tail[blocks * 64 - 8 + k] = hi >> (24 - 8 * k);
        tail[blocks * 64 - 4 + k] = lo >> (24 - 8 * k);
    }
    tail[rem / 8 + 4] = 0x80;
    for (unsigned long long base = 0; base < hashes; base += 4) {
        uint32_t state[8][4], words[16][4];
        unsigned char tails[4][128];
        unsigned active = hashes - base < 4 ? (unsigned)(hashes - base) : 4;
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(tails[lane], tail, sizeof(tail));
            uint32_t counter = (uint32_t)(base + lane + 1);
            for (unsigned k = 0; k < 4; ++k)
                tails[lane][rem / 8 + k] = counter >> (24 - 8 * k);
            for (unsigned k = 0; k < 8; ++k) state[k][lane] = prefix[k];
        }
        for (unsigned block = 0; block < blocks; ++block) {
            for (unsigned k = 0; k < 16; ++k)
                for (unsigned lane = 0; lane < 4; ++lane) {
                    const unsigned char *p = tails[lane] + block * 64 + k * 4;
                    words[k][lane] = (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16
                                    | (uint32_t)p[2] << 8 | p[3];
                }
            pqf_ops_sm3_compress4(state, words);
        }
        for (unsigned lane = 0; lane < active; ++lane)
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    result[(base + lane) * 32 + k * 4 + byte] =
                        state[k][lane] >> (24 - 8 * byte);
    }
}
#endif
