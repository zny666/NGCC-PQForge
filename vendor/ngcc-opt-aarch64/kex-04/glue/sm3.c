/*
 * SM3 Hash Function (GB/T 32905-2016)
 *
 * Independent module providing core SM3 primitives.
 * When DKE_USE_AVX2 is defined, the compression function uses AVX2
 * to accelerate message expansion and precomputes round constants.
 */
#include "sm3.h"
#include <string.h>
#include <stdlib.h>
#include <stdio.h>

#if defined(DKE_USE_AVX2)
#include <immintrin.h>
#elif defined(DKE_USE_AARCH64)
#include <arm_neon.h>
#endif

/* ---- Internal macros (same as original) ---- */

#define FF1(x, y, z) ((x) ^ (y) ^ (z))
#define FF2(x, y, z) (((x) & (y)) | ((x) & (z)) | ((y) & (z)))
#define GG1(x, y, z) ((x) ^ (y) ^ (z))
#define GG2(x, y, z) ((((y) ^ (z)) & (x)) ^ (z))
#define ROTL32(a, n)  (((a) << (n)) | (((a) & 0xFFFFFFFFU) >> (32 - (n))))
#define P0(x) ((x) ^ ROTL32((x), 9) ^ ROTL32((x), 17))
#define P1(x) ((x) ^ ROTL32((x), 15) ^ ROTL32((x), 23))
#define PUT32(a, b) do { \
    (a)[0] = (unsigned char)((b) >> 24); \
    (a)[1] = (unsigned char)((b) >> 16); \
    (a)[2] = (unsigned char)((b) >> 8);  \
    (a)[3] = (unsigned char)(b);         \
} while(0)

/* ---- SM3 IV ---- */

void dke_sm3_init(unsigned int digest[8]) {
    digest[0] = 0x7380166F;
    digest[1] = 0x4914B2B9;
    digest[2] = 0x172442D7;
    digest[3] = 0xDA8A0600;
    digest[4] = 0xA96F30BC;
    digest[5] = 0x163138AA;
    digest[6] = 0xE38DEE4D;
    digest[7] = 0xB0FB0E4E;
}

/* Candidate-local native assembly compression. */
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void dke_sm3_compress(unsigned int *s, const unsigned char *m, unsigned long long n) {
    pqf_sm3_compress(s, m, n);
}

/* ---- Full SM3 hash (bit-level) ---- */

void dke_sm3_hash(const unsigned char *msg,
                  unsigned long long msg_bitlen,
                  unsigned char *dgst) {
    unsigned long long block_num = msg_bitlen / 512;
    unsigned long long remain = msg_bitlen & 0x1FF;

    unsigned int digest[8];
    dke_sm3_init(digest);

    if (block_num != 0)
        dke_sm3_compress(digest, msg, block_num);

    unsigned char block[64];
    memset(block, 0, 64);
    memcpy(block, msg + block_num * 64, (remain + 7) >> 3);
    block[remain >> 3] &= ((0xFF00 >> (remain & 0x7)) & 0xFF);
    block[remain >> 3] |= (1 << (7 - (remain & 0x7)));

    if (remain <= 512 - 65) {
        memset(block + (remain >> 3) + 1, 0, (512 - remain - 65) >> 3);
    } else {
        memset(block + (remain >> 3) + 1, 0, (512 - remain - 1) >> 3);
        dke_sm3_compress(digest, block, 1);
        memset(block, 0, 64 - 8);
    }

    PUT32(block + 56, block_num >> 32 << 9);
    PUT32(block + 60, (block_num << 9) + remain);
    dke_sm3_compress(digest, block, 1);

    for (int i = 0; i < 8; i++)
        PUT32(dgst + i * 4, digest[i]);
}

/* ---- Byte-aligned convenience wrapper ---- */

void dke_sm3_hash_bytes(const unsigned char *msg,
                        unsigned long long msg_bytes,
                        unsigned char *dgst) {
    dke_sm3_hash(msg, msg_bytes * 8, dgst);
}

/* ---- Normalize ---- */

void dke_sm3_normalize(unsigned char *input, unsigned long long total_bits) {
    unsigned long long full_bytes = total_bits / 8;
    unsigned long long remaining_bits = total_bits % 8;
    if (remaining_bits > 0)
        input[full_bytes] = input[full_bytes] & ~((1 << (8 - remaining_bits)) - 1);
}

/* ---- HMAC-SM3 ---- */

#define HMAC_L1 512
#define HMAC_L2 256

int dke_sm3_hmac(const unsigned char *msg,
                 unsigned long long msg_len_bits,
                 const unsigned char *key,
                 unsigned long long key_len_bits,
                 unsigned char *mac) {
    unsigned char K[HMAC_L1 / 8] = {0};
    memcpy(K, key, key_len_bits / 8);

    unsigned char K1[HMAC_L1 / 8], K2[HMAC_L1 / 8];
    unsigned long long i;
    for (i = 0; i < HMAC_L1 / 8; i++) {
        K1[i] = K[i] ^ 0x36;
        K2[i] = K[i] ^ 0x5C;
    }

    unsigned long long msg_bytes = (msg_len_bits + 7) / 8;
    unsigned char temp1[HMAC_L1 / 8 + msg_bytes]; /* VLA — bare-metal safe */
    memcpy(temp1, K1, HMAC_L1 / 8);
    memcpy(temp1 + HMAC_L1 / 8, msg, msg_bytes);

    unsigned char H1[HMAC_L2 / 8];
    dke_sm3_hash(temp1, HMAC_L1 + msg_len_bits, H1);

    unsigned char temp2[HMAC_L1 / 8 + HMAC_L2 / 8];
    memcpy(temp2, K2, HMAC_L1 / 8);
    memcpy(temp2 + HMAC_L1 / 8, H1, HMAC_L2 / 8);

    unsigned char H2[HMAC_L2 / 8];
    dke_sm3_hash(temp2, HMAC_L1 + HMAC_L2, H2);

    memcpy(mac, H2, HMAC_L2 / 8);
    return SM3_SUCCESS;
}
