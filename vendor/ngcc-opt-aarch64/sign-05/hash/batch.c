#include "batch.h"
#include <stdlib.h>
#include <string.h>

void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);
void pqf_sm3_compress(uint32_t *state, const uint8_t *blocks, unsigned long long count);

/* H2_3: common transcript, little-endian trial counter, domain 11.
 * The 128-bit instance squeezes XOF block one; 256 bits uses plain SM3. */
int chinith_grind_batch(const uint8_t *prefix, size_t len, uint32_t counter,
                        unsigned outbytes, uint8_t *const digest[4], size_t count)
{
    if (!count) return 0;
    if (count > 4 || (outbytes != 16 && outbytes != 32) || len > SIZE_MAX-81)
        return -1;
    uint32_t initial[8] = {
        0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    size_t full = len/64, rem = len%64;
    if (full) pqf_sm3_compress(initial, prefix, full);
    size_t appended = outbytes == 16 ? 9 : 5;
    size_t total = rem+appended, stride = (total+72)&~(size_t)63;
    uint8_t tails[4][128] = {{0}};
    for (unsigned lane = 0; lane < 4; ++lane) {
        uint8_t *p = tails[lane];
        if (rem) memcpy(p, prefix+full*64, rem);
        uint32_t c = counter+(lane < count ? lane : 0);
        for (unsigned k = 0; k < 4; ++k) p[rem+k] = c>>(k*8);
        p[rem+4] = 11;
        if (outbytes == 16) p[rem+8] = 1;
        p[total] = 0x80;
        uint64_t bits = (uint64_t)(len+appended)*8;
        uint32_t hi = (uint32_t)(((bits/512)>>32)<<9), lo = (uint32_t)bits;
        for (unsigned k = 0; k < 4; ++k) {
            p[stride-8+k] = hi>>(24-8*k);
            p[stride-4+k] = lo>>(24-8*k);
        }
    }
    uint32_t state[8][4], words[16][4];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 4; ++lane) state[k][lane] = initial[k];
    for (size_t off = 0; off < stride; off += 64) {
        for (unsigned k = 0; k < 16; ++k)
            for (unsigned lane = 0; lane < 4; ++lane) {
                uint32_t x;
                memcpy(&x, tails[lane]+off+k*4, 4);
                words[k][lane] = __builtin_bswap32(x);
            }
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < count; ++lane)
        for (unsigned k = 0; k < outbytes/4; ++k) {
            uint32_t x = __builtin_bswap32(state[k][lane]);
            memcpy(digest[lane]+k*4, &x, 4);
        }
    return 0;
}

static const uint8_t hmac_key[64] = {
    0x53,0x07,0xf6,0xd5,0xeb,0x6a,0x3c,0xed,0x3d,0x24,0xc5,0x3c,0xc9,0xc8,0x2c,0xce,
    0x2f,0x89,0x36,0x39,0x70,0x23,0xf0,0x69,0x5c,0x26,0xc8,0x0c,0x1a,0xb1,0x82,0xa7,
    0x1d,0xb0,0x2b,0xa9,0x2f,0x54,0x40,0x18,0x11,0x5a,0x96,0xe7,0x19,0x66,0x2c,0xa3,
    0x2b,0x7c,0x7e,0xfc,0x0a,0x6d,0x24,0x82,0x15,0x07,0x66,0xba,0x6f,0x65,0x5b,0x8e};

/* Hash prefix || lane message || suffix with the submission's length words.
 * The four state lanes remain independent throughout the compression. */
static int hash4(const uint8_t *const msg[4], size_t len,
                  const uint8_t *prefix, size_t prelen,
                  const uint8_t *suffix, size_t suflen, uint8_t output[4][32])
{
    if (len > SIZE_MAX - prelen - suflen - 72) return -1;
    size_t total = prelen + len + suflen;
    size_t stride = (total + 72) & ~(size_t)63;
    if (stride > SIZE_MAX/4) return -1;
    uint8_t local[2048];
    uint8_t *buffer = stride <= sizeof(local)/4 ? local : malloc(stride*4);
    if (!buffer) return -2;
    memset(buffer, 0, stride*4);
    for (unsigned lane = 0; lane < 4; ++lane) {
        uint8_t *p = buffer + stride*lane;
        if (prelen) memcpy(p, prefix, prelen);
        if (len) memcpy(p+prelen, msg[lane], len);
        if (suflen) memcpy(p+prelen+len, suffix, suflen);
        p[total] = 0x80;
        uint32_t hi = (uint32_t)((((uint64_t)total/64) >> 32) << 9);
        uint32_t lo = (uint32_t)((uint64_t)total*8);
        for (unsigned k = 0; k < 4; ++k) {
            p[stride-8+k] = hi >> (24-8*k);
            p[stride-4+k] = lo >> (24-8*k);
        }
    }
    static const uint32_t initial[8] = {
        0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    uint32_t state[8][4], words[16][4];
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned lane = 0; lane < 4; ++lane) state[k][lane] = initial[k];
    for (size_t offset = 0; offset < stride; offset += 64) {
        for (unsigned k = 0; k < 16; ++k)
            for (unsigned lane = 0; lane < 4; ++lane) {
                uint32_t x;
                memcpy(&x, buffer+lane*stride+offset+k*4, 4);
                words[k][lane] = __builtin_bswap32(x);
            }
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned k = 0; k < 8; ++k) {
            uint32_t x = __builtin_bswap32(state[k][lane]);
            memcpy(output[lane]+k*4, &x, 4);
        }
    if (buffer != local) free(buffer);
    return 0;
}

static int hmac4(const uint8_t *const msg[4], size_t len,
                  const uint8_t *prefix, size_t prelen,
                  const uint8_t *suffix, size_t suflen, uint8_t output[4][32])
{
    uint8_t ipad[66], opad[64], inner[4][32];
    for (unsigned k = 0; k < 64; ++k) {
        ipad[k] = hmac_key[k] ^ 0x36;
        opad[k] = hmac_key[k] ^ 0x5c;
    }
    if (prelen) memcpy(ipad+64, prefix, prelen);
    int rc = hash4(msg, len, ipad, 64+prelen, suffix, suflen, inner);
    if (rc) return rc;
    const uint8_t *p[4] = {inner[0],inner[1],inner[2],inner[3]};
    return hash4(p, 32, opad, 64, NULL, 0, output);
}

int chinith_h1_batch(unsigned lambda_bytes, const uint8_t *const msg[4], size_t len,
                     uint8_t *const digest[4], size_t count)
{
    if (!count || count > 4 || (lambda_bytes != 16 && lambda_bytes != 32 && lambda_bytes != 64))
        return -1;
    const uint8_t *p[4];
    for (unsigned lane = 0; lane < 4; ++lane) p[lane] = msg[lane < count ? lane : 0];
    const uint8_t domain = 1;
    uint8_t h1[4][32], h2[4][32], h3[4][32], h4[4][32], k1[4][32], k2[4][32], k3[4][32], k4[4][32];
    if (lambda_bytes == 16) {
        int rc = hash4(p, len, NULL, 0, &domain, 1, h1);
        if (rc) return rc;
        for (unsigned lane = 0; lane < count; ++lane) memcpy(digest[lane], h1[lane], 32);
        return 0;
    }
    uint8_t prefix[2] = {(uint8_t)(lambda_bytes/16),0};
    uint8_t suffix[3] = {1,prefix[0],0};
    int rc = hmac4(p, len, prefix, 2, &domain, 1, k1);
    if (rc) return rc;
    rc = hash4(p, len, NULL, 0, suffix, 3, h1);
    if (rc) return rc;
    uint8_t joined[4][96];
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(joined[lane], k1[lane], 32);
        memcpy(joined[lane]+32, h1[lane], 32);
        p[lane] = joined[lane];
    }
    rc = hash4(p, 64, NULL, 0, NULL, 0, h2);
    if (rc) return rc;
    if (lambda_bytes == 64) {
        for (unsigned lane = 0; lane < 4; ++lane) p[lane] = h1[lane];
        rc = hmac4(p, 32, NULL, 0, NULL, 0, k2);
        if (rc) return rc;
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(joined[lane], h2[lane], 32);
            memcpy(joined[lane]+32, k2[lane], 32);
            p[lane] = joined[lane];
        }
        rc = hash4(p, 64, NULL, 0, NULL, 0, h3);
        if (rc) return rc;
        for (unsigned lane = 0; lane < 4; ++lane) p[lane] = h2[lane];
        rc = hmac4(p, 32, NULL, 0, NULL, 0, k3);
        if (rc) return rc;
        for (unsigned lane = 0; lane < 4; ++lane) p[lane] = h3[lane];
        rc = hmac4(p, 32, NULL, 0, NULL, 0, k4);
        if (rc) return rc;
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(joined[lane], k3[lane], 32);
            memcpy(joined[lane]+32, h3[lane], 32);
            memcpy(joined[lane]+64, k4[lane], 32);
            p[lane] = joined[lane];
        }
        rc = hash4(p, 96, NULL, 0, NULL, 0, h4);
        if (rc) return rc;
    }
    for (unsigned lane = 0; lane < count; ++lane) {
        memcpy(digest[lane], h1[lane], 32);
        memcpy(digest[lane]+32, h2[lane], 32);
        if (lambda_bytes == 64) {
            memcpy(digest[lane]+64, h3[lane], 32);
            memcpy(digest[lane]+96, h4[lane], 32);
        }
    }
    return 0;
}
