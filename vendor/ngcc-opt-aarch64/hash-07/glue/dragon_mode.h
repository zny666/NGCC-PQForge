/*
 * Dragon Sponge-F mode. Parameters and IVs come from the submission header.
 * Keep the public API's fixed-output and arbitrary-bit XOF rules unchanged.
 */
#include "CryptHash_AlgorithmInstance.h"
#include <string.h>

extern void pqf_dragon_blocks(u64 X[5][5], const unsigned char *msg,
                              unsigned long long blocks,
                              unsigned long long capacity_lanes);

static u64 dragon_load_be(const unsigned char *p) {
    u64 w;
    memcpy(&w, p, sizeof(w));
    return __builtin_bswap64(w);
}

static void dragon_store_be(unsigned char *p, u64 w) {
    w = __builtin_bswap64(w);
    memcpy(p, &w, sizeof(w));
}

static void dragon_forward(u64 X[5][5]) {
    pqf_dragon_blocks(X, NULL, 1, IV_LANE_NUM);
}

static void dragon_absorb_message(u64 X[5][5], const unsigned char *msg,
                                  unsigned long long bits) {
    unsigned long long blocks = bits / RATE_BITS;
    unsigned int rem = (unsigned int)(bits % RATE_BITS);
    if (blocks != 0) {
        pqf_dragon_blocks(X, msg, blocks, IV_LANE_NUM);
        msg += blocks * RATE_BYTES;
    }

    /* Read only complete words and the declared tail, with no pad buffer. */
    unsigned int words = rem / 64;
    for (unsigned int i = 0; i < words; ++i) {
        unsigned int lane = 24 - i;
        X[lane % 5][lane / 5] ^= dragon_load_be(msg + 8 * i);
    }
    unsigned int tail = rem % 64;
    unsigned int bytes = tail / 8;
    unsigned int partial = tail % 8;
    u64 last = 0;
    for (unsigned int i = 0; i < bytes; ++i) {
        last |= (u64)msg[8 * words + i] << (56 - 8 * i);
    }
    if (partial != 0) {
        last |= (u64)(msg[8 * words + bytes] & (0xffU << (8 - partial)))
                << (56 - 8 * bytes);
    }
    last |= (u64)1 << (63 - tail);
    unsigned int lane = 24 - words;
    X[lane % 5][lane / 5] ^= last;

    int extra = rem == RATE_BITS - 1;
    X[0][0] ^= (u64)!extra;
    dragon_forward(X);
    if (extra) {
        X[0][0] ^= 1;
        dragon_forward(X);
    }
}

#ifdef SQUEEZE_BIT_LENGTH
extern void pqf_dragon_squeeze(u64 X[5][5], unsigned char *out,
                               unsigned long long blocks,
                               unsigned long long capacity_lanes,
                               unsigned long long squeeze_lanes);

/* All nonfinal squeeze blocks are byte-aligned; only the final word is short. */
static void dragon_extract(u64 X[5][5], unsigned char *out,
                            unsigned int bits) {
    unsigned int words = bits / 64;
    for (unsigned int i = 0; i < words; ++i) {
        unsigned int lane = SQUEEZE_LANE_NUM - 1 - i;
        dragon_store_be(out + 8 * i, X[lane % 5][lane / 5]);
    }
    unsigned int tail = bits % 64;
    if (tail != 0) {
        unsigned int lane = SQUEEZE_LANE_NUM - 1 - words;
        u64 w = X[lane % 5][lane / 5];
        unsigned int bytes = tail / 8;
        for (unsigned int i = 0; i < bytes; ++i) {
            out[8 * words + i] = (unsigned char)(w >> (56 - 8 * i));
        }
        unsigned int partial = tail % 8;
        if (partial != 0) {
            out[8 * words + bytes] =
                (unsigned char)(w >> (56 - 8 * bytes)) &
                (unsigned char)(0xffU << (8 - partial));
        }
    }
}
#endif

int CryptHash(int digest_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *digest) {
#ifdef SQUEEZE_BIT_LENGTH
    if (digest_len_bits < 0) {
        return -1;
    }
#else
    (void)digest_len_bits;
#endif
    u64 X[5][5] = {0};
    for (unsigned int i = 0; i < IV_LANE_NUM; ++i) {
        X[i % 5][i / 5] = IV[IV_LANE_NUM - 1 - i];
    }
    dragon_absorb_message(X, msg, msg_len_bits);

#ifdef SQUEEZE_BIT_LENGTH
    unsigned int requested = (unsigned int)digest_len_bits;
    unsigned int blocks = requested / SQUEEZE_BIT_LENGTH;
    unsigned int tail = requested % SQUEEZE_BIT_LENGTH;
    if (blocks != 0) {
        if (blocks == 1) {
            dragon_extract(X, digest, SQUEEZE_BIT_LENGTH);
        } else {
            pqf_dragon_squeeze(X, digest, blocks, IV_LANE_NUM, SQUEEZE_LANE_NUM);
        }
        digest += (size_t)blocks * (SQUEEZE_BIT_LENGTH / 8);
    }
    if (tail != 0) {
        if (blocks != 0) {
            dragon_forward(X);
        }
        dragon_extract(X, digest, tail);
    }
#else
    for (unsigned int i = 0; i < DIGEST_LANE_NUM; ++i) {
        unsigned int lane = DIGEST_LANE_NUM - 1 - i;
        dragon_store_be(digest + 8 * i, X[lane % 5][lane / 5]);
    }
#endif
    return 0;
}
