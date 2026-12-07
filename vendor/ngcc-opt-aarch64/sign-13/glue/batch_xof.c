#include <stddef.h>
#include <stdint.h>
#include <string.h>

void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

static void compress_messages(uint32_t state[8][4], const unsigned char *input[4])
{
    uint32_t words[16][4];
    for (unsigned k = 0; k < 16; ++k) {
        for (unsigned lane = 0; lane < 4; ++lane) {
            const unsigned char *p = input[lane] + 4 * k;
            words[k][lane] = (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
                             (uint32_t)p[2] << 8 | p[3];
        }
    }
    pqf_sm3_compress4(state, words);
}

/* Four independent byte-aligned ICCS XOFs, with the same length and counter. */
void gw_pseudoXOF4(size_t bytes, const void *const input[4], size_t length,
                  void *const output[4])
{
    static const uint32_t iv[8] = {0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
                                  0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e};
    uint32_t prefix[8][4];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 4; ++lane)
            prefix[k][lane] = iv[k];
    size_t full = length / 64, rem = length % 64;
    const unsigned char *blocks[4];
    for (size_t block = 0; bytes && block < full; ++block) {
        for (unsigned lane = 0; lane < 4; ++lane)
            blocks[lane] = (const unsigned char *)input[lane] + block * 64;
        compress_messages(prefix, blocks);
    }
    unsigned char tails[4][128] = {{0}};
    unsigned count = rem + 4 + 9 <= 64 ? 1 : 2;
    uint64_t bits = (uint64_t)length * 8 + 32;
    uint32_t hi = (uint32_t)(((bits / 512) >> 32) << 9);
    uint32_t lo = (uint32_t)bits;
    for (unsigned lane = 0; lane < 4; ++lane) {
        if (rem && bytes)
            memcpy(tails[lane], (const unsigned char *)input[lane] + full * 64, rem);
        tails[lane][rem + 4] = 0x80;
        for (unsigned k = 0; k < 4; ++k) {
            tails[lane][count * 64 - 8 + k] = hi >> (24 - 8 * k);
            tails[lane][count * 64 - 4 + k] = lo >> (24 - 8 * k);
        }
    }
    for (size_t offset = 0; offset < bytes; offset += 32) {
        uint32_t counter = (uint32_t)(offset / 32 + 1);
        uint32_t state[8][4];
        memcpy(state, prefix, sizeof(state));
        for (unsigned lane = 0; lane < 4; ++lane)
            for (unsigned k = 0; k < 4; ++k)
                tails[lane][rem + k] = counter >> (24 - 8 * k);
        for (unsigned block = 0; block < count; ++block) {
            for (unsigned lane = 0; lane < 4; ++lane)
                blocks[lane] = tails[lane] + block * 64;
            compress_messages(state, blocks);
        }
        size_t take = bytes - offset < 32 ? bytes - offset : 32;
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned char *p = (unsigned char *)output[lane] + offset;
            for (size_t k = 0; k < take; ++k)
                p[k] = state[k / 4][lane] >> (24 - 8 * (k % 4));
        }
    }
}
