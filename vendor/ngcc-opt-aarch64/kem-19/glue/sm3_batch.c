/* Batched ICCS SM3 counter-mode XOF: shared prefix state plus four
 * independent counter blocks per pqf_sm3_compress4 call. */
#include <stdint.h>
#include <string.h>
#include "sm3_batch.h"
#include "../../_shared/sm3/xof.h"

static const uint32_t sm3_iv[8] = {
    0x7380166fu, 0x4914b2b9u, 0x172442d7u, 0xda8a0600u,
    0xa96f30bcu, 0x163138aau, 0xe38dee4du, 0xb0fb0e4eu
};

static void store_be32(unsigned char *p, uint32_t v)
{
    p[0] = (unsigned char)(v >> 24);
    p[1] = (unsigned char)(v >> 16);
    p[2] = (unsigned char)(v >> 8);
    p[3] = (unsigned char)v;
}

void pqf_sm3_xof_read(unsigned char *out, unsigned long long outlen,
                      unsigned long long offset,
                      const unsigned char *msg, unsigned long long msglen)
{
    uint32_t state[8];
    unsigned char tail[128];
    unsigned long long full, first, last, base;
    unsigned long long bits;
    unsigned rem, blocks;

    if (!outlen) return;

    memcpy(state, sm3_iv, sizeof(state));
    full = msglen >> 6;
    rem = (unsigned)(msglen & 63u);
    if (full) pqf_sm3_compress(state, msg, full);

    memset(tail, 0, sizeof(tail));
    if (rem) memcpy(tail, msg + (full << 6), rem);

    /* Message is byte aligned: (msg || BE32(counter)) with SM3 padding. */
    bits = (msglen + 4u) * 8u;
    blocks = (unsigned)((bits + 576u) / 512u); /* 1 or 2 */

    first = offset >> 5;
    last = (offset + outlen - 1u) >> 5;
    for (base = first & ~3ull; base <= last; base += 4) {
        unsigned char tails[4][128];
        unsigned char dig[4][32];
        uint32_t words[16][4], st4[8][4];
        unsigned active, lane, k, b;

        for (lane = 0; lane < 4; ++lane) {
            unsigned char *p = tails[lane];
            uint32_t ctr = (uint32_t)(base + lane + 1u);
            memcpy(p, tail, blocks * 64u);
            store_be32(p + rem, ctr);
            p[rem + 4] = 0x80;
            for (k = 0; k < 8; ++k)
                p[blocks * 64u - 8u + k] = (unsigned char)(bits >> (56 - 8 * k));
        }
        active = (unsigned)(last - base + 1u);
        if (active > 4u) active = 4u;

        if (active == 1u) {
            uint32_t single[8];
            memcpy(single, sm3_iv, sizeof(single));
            pqf_sm3_compress(single, tails[0], blocks);
            for (k = 0; k < 8; ++k)
                store_be32(dig[0] + 4 * k, single[k]);
        } else {
            for (k = 0; k < 8; ++k)
                for (lane = 0; lane < 4; ++lane) st4[k][lane] = sm3_iv[k];
            for (b = 0; b < blocks; ++b) {
                for (k = 0; k < 16; ++k)
                    for (lane = 0; lane < 4; ++lane) {
                        const unsigned char *p = tails[lane] + b * 64u + k * 4u;
                        words[k][lane] = (uint32_t)p[0] << 24 |
                                         (uint32_t)p[1] << 16 |
                                         (uint32_t)p[2] << 8 | p[3];
                    }
                pqf_sm3_compress4(st4, words);
            }
            for (lane = 0; lane < 4; ++lane)
                for (k = 0; k < 8; ++k)
                    store_be32(dig[lane] + 4 * k, st4[k][lane]);
        }

        for (lane = 0; lane < active; ++lane) {
            unsigned long long bstart = (base + lane) << 5;
            unsigned long long lo, hi, n;
            if (bstart + 32u <= offset || bstart >= offset + outlen) continue;
            lo = bstart < offset ? offset - bstart : 0;
            hi = bstart + 32u < offset + outlen ? bstart + 32u : offset + outlen;
            n = hi - (bstart + lo);
            memcpy(out + (bstart + lo - offset), dig[lane] + lo, (size_t)n);
        }
    }
}

int pqf_pseudoXOF_bits(unsigned long long outbits, const unsigned char *msg,
                       unsigned long long bits, unsigned char *out)
{
    return pqf_pseudoXOF(outbits, msg, bits, out);
}
