/* ICCS bit-string XOF glue. The original helper include retains its notice. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);
void pqf_sm3_compress8(uint32_t state[8][8], const uint32_t words[16][8]);

/* Fixed byte-aligned one-block tails share every word except the counter. */
static void pqf_counter_hash8(const unsigned char tail[128], unsigned offset,
                             const uint32_t prefix[8], unsigned base,
                             unsigned char output[8][32])
{
    uint32_t state[8][8], words[16][8];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 8; ++lane) state[k][lane] = prefix[k];
    for (unsigned k = 0; k < 16; ++k) {
        const unsigned char *p = tail + k*4;
        uint32_t value = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16
                         | (uint32_t)p[2]<<8 | p[3];
        for (unsigned lane = 0; lane < 8; ++lane) words[k][lane] = value;
    }
    for (unsigned byte = 0; byte < 4; ++byte) {
        unsigned word = (offset+byte)/4;
        unsigned shift = 24 - 8*((offset+byte)%4);
        for (unsigned lane = 0; lane < 8; ++lane) {
            uint32_t value = (base+lane) >> (24-8*byte) & 255;
            words[word][lane] = (words[word][lane] & ~(255u << shift))
                               | (value << shift);
        }
    }
    pqf_sm3_compress8(state, words);
    for (unsigned lane = 0; lane < 8; ++lane)
        for (unsigned k = 0; k < 8; ++k)
            for (unsigned byte = 0; byte < 4; ++byte)
                output[lane][k*4+byte] = state[k][lane] >> (24-8*byte);
}

static void pqf_tail_hash8(const unsigned char tails[8][128], unsigned count,
                          const uint32_t prefix[8], unsigned char output[8][32])
{
    uint32_t state[8][8], words[16][8];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 8; ++lane) state[k][lane] = prefix[k];
    for (unsigned block = 0; block < count; ++block) {
        for (unsigned k = 0; k < 16; ++k)
            for (unsigned lane = 0; lane < 8; ++lane) {
                const unsigned char *p = tails[lane] + block*64 + k*4;
                words[k][lane] = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16
                                | (uint32_t)p[2]<<8 | p[3];
            }
        pqf_sm3_compress8(state, words);
    }
    for (unsigned lane = 0; lane < 8; ++lane)
        for (unsigned k = 0; k < 8; ++k)
            for (unsigned byte = 0; byte < 4; ++byte)
                output[lane][k*4+byte] = state[k][lane] >> (24-8*byte);
}

static void pqf_tail_hash4(const unsigned char tails[4][128], unsigned count,
                          const uint32_t prefix[8], unsigned char output[4][32])
{
    uint32_t state[8][4], words[16][4];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 4; ++lane) state[k][lane] = prefix[k];
    for (unsigned block = 0; block < count; ++block) {
        for (unsigned k = 0; k < 16; ++k)
            for (unsigned lane = 0; lane < 4; ++lane) {
                const unsigned char *p = tails[lane] + block*64 + k*4;
                words[k][lane] = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16
                                | (uint32_t)p[2]<<8 | p[3];
            }
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned k = 0; k < 8; ++k)
            for (unsigned byte = 0; byte < 4; ++byte)
                output[lane][k*4+byte] = state[k][lane] >> (24-8*byte);
}

static int pqf_pseudoXOF(unsigned long long outbits, const unsigned char *msg,
                         unsigned long long bits, unsigned char *out)
{
    /* Keep the reference allocation failure contract and output staging,
     * including safe input/output aliasing. */
    unsigned char *scratch = malloc((bits + 7) / 8 + 4);
    if (!scratch) {
        fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n",
                __FILE__, __LINE__);
        return -2;
    }
    unsigned char *result = malloc((outbits + 255) / 8);
    if (!result) {
        free(scratch);
        fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n",
                __FILE__, __LINE__);
        return -2;
    }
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
    for (unsigned long long base = 0; base < hashes;) {
        unsigned width = hashes-base > 4 ? 8 : 4;
        unsigned char tails[8][128];
        unsigned char digests[8][32];
        for (unsigned lane = 0; lane < width; ++lane) {
            unsigned char *p = tails[lane];
            memcpy(p, tail, sizeof(tail));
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
        unsigned active = hashes-base < width ? (unsigned)(hashes-base) : width;
        if (active == 1) {
            uint32_t single[8];
            memcpy(single, prefix, sizeof(single));
            pqf_sm3_compress(single, tails[0], count);
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    digests[0][k*4+byte] = single[k] >> (24-8*byte);
        } else if (width == 8) {
            pqf_tail_hash8(tails, count, prefix, digests);
        } else {
            pqf_tail_hash4(tails, count, prefix, digests);
        }
        memcpy(result+base*32, digests, active*32);
        base += active;
    }
    if (outbits) memcpy(out, result, (outbits + 7) / 8);
    if (outbits % 8) out[outbits/8] &= 0xff << (8 - outbits%8);
    free(scratch);
    free(result);
    return 0;
}
