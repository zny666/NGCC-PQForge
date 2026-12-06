#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "cedrusc_fors_prefix.h"

#ifndef PQF_XOF_DIAGNOSTIC_FILE
#error "Supply the exact installed xof.h __FILE__ string, never a new filename"
#endif

void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_sm3_compress4(uint32_t[8][4], const uint32_t[16][4]);

static void cedrusc_prefix_compress(struct cedrusc_prefix_scope *scope,
                                    unsigned int *state,
                                    const unsigned char *msg,
                                    unsigned long long blocks)
{
#ifdef PQF_SM3_TRACE
    (void)scope;
    pqf_sm3_compress(state, msg, blocks);
#else
    static const uint32_t iv[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    if (!scope || !blocks || memcmp(state, iv, sizeof(iv)) ||
        (scope->valid && memcmp(msg, scope->block, sizeof(scope->block)))) {
        pqf_sm3_compress(state, msg, blocks);
        return;
    }
    if (!scope->valid) {
        memcpy(scope->block, msg, sizeof(scope->block));
        pqf_sm3_compress(state, msg, 1);
        memcpy(scope->state, state, sizeof(scope->state));
        scope->valid = 1;
    } else {
        memcpy(state, scope->state, sizeof(scope->state));
    }
    if (blocks > 1)
        pqf_sm3_compress(state, msg + 64, blocks - 1);
#endif
}

/* Pinned xof.h body below. Its two changed lines are the scoped signature and
 * prefix-compression dispatch. Keep every other line and logical line number. */
#line 1 PQF_XOF_DIAGNOSTIC_FILE
/* ICCS bit-string XOF glue. The original helper include retains its notice. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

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

int cedrusc_scoped_xof(struct cedrusc_prefix_scope *scope, unsigned long long outbits, const unsigned char *msg,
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
        cedrusc_prefix_compress(scope, prefix, msg, full);
    unsigned char tail[128] = {0};
    if (hashes && rem) memcpy(tail, msg + full * 64, (rem + 7) / 8);
    unsigned shift = rem % 8;
    if (shift) tail[rem / 8] &= 0xff << (8 - shift);
    for (unsigned long long base = 0; base < hashes; base += 4) {
        unsigned char tails[4][128];
        unsigned char digests[4][32];
        for (unsigned lane = 0; lane < 4; ++lane) {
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
    free(scratch);
    free(result);
    return 0;
}
