/* The portable adapter remains intact; only its eight-row helper is replaced. */
#define sm3_bounded_xof8_a_rows pqf_unused_sm3_rows_scalar
#include "hash_sm3_portable.c"
#undef sm3_bounded_xof8_a_rows

void pqf_scloud_sm3_compress4(uint32_t state[8][4],
                            const uint32_t block[16][4]);
int pqf_scloud_sm3_compress16(uint32_t state[8][16],
                            const uint32_t block[16][16]);
int pqf_scloud_sm3_expand16(uint32_t state[8][16],
                          const uint32_t block[16][16], uint32_t *, size_t);

static uint32_t load_be(const uint8_t *p)
{
    return ((uint32_t)p[0] << 24) | ((uint32_t)p[1] << 16) |
           ((uint32_t)p[2] << 8) | p[3];
}

int sm3_bounded_xof8_a_rows(uint8_t *out[8], size_t outlen,
                          const uint8_t *seed, uint32_t row_start)
{
    static const uint32_t iv[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    enum { MSG = scloudplus_seedA_bytes + 4 };
    _Static_assert(MSG + 4 <= 55, "One-block SM3 row expansion");
#if defined(SCLOUDPLUS_ASM_SME)
    uint32_t words16[16][16] = {{0}};
    for (size_t lane = 0; lane < 16; ++lane) {
        uint8_t b[64] = {0};
        uint32_t row = row_start + (uint32_t)(lane % 8);
        memcpy(b, seed, scloudplus_seedA_bytes);
        for (size_t j = 0; j < 4; ++j)
            b[scloudplus_seedA_bytes + j] = (uint8_t)(row >> (8*j));
        b[MSG + 4] = 0x80;
        b[63] = (uint8_t)((MSG + 4) * 8);
        b[62] = (uint8_t)(((MSG + 4) * 8) >> 8);
        for (size_t j = 0; j < 16; ++j)
            words16[j][lane] = load_be(b + 4*j);
    }
    _Static_assert(scloudplus_seedA_bytes == 16, "SME counter word placement");
    if (outlen == 0) return 0;
    size_t blocks = (outlen+63)/64;
    uint32_t state16[8][16], digests[blocks][8][16];
    for (size_t j = 0; j < 8; ++j)
        for (size_t lane = 0; lane < 16; ++lane)
            state16[j][lane] = iv[j];
    if (pqf_scloud_sm3_expand16(state16, words16, (uint32_t *)digests, blocks)) {
        sm3_secure_zeroize(words16, sizeof(words16));
        return pqf_unused_sm3_rows_scalar(out, outlen, seed, row_start);
    }
    for (size_t b = 0; b < blocks; ++b) {
        for (size_t lane = 0; lane < 16; ++lane) {
            size_t offset = 64*b + 32*(lane/8);
            if (offset >= outlen) continue;
            uint32_t digest[8];
            for (size_t j = 0; j < 8; ++j)
                digest[j] = __builtin_bswap32(digests[b][j][lane]);
            size_t take = outlen-offset < 32 ? outlen-offset : 32;
            memcpy(out[lane%8] + offset, digest, take);
        }
    }
    sm3_secure_zeroize(words16, sizeof(words16));
    return 0;
#else
    uint32_t words[2][16][4] = {{{0}}};
    for (size_t group = 0; group < 2; ++group) {
        for (size_t lane = 0; lane < 4; ++lane) {
            uint8_t b[64] = {0};
            uint32_t row = row_start + (uint32_t)(4 * group + lane);
            memcpy(b, seed, scloudplus_seedA_bytes);
            for (size_t j = 0; j < 4; ++j)
                b[scloudplus_seedA_bytes + j] = (uint8_t)(row >> (8*j));
            b[MSG + 4] = 0x80;
            b[63] = (uint8_t)((MSG + 4) * 8);
            b[62] = (uint8_t)(((MSG + 4) * 8) >> 8);
            for (size_t j = 0; j < 16; ++j)
                words[group][j][lane] = load_be(b + 4*j);
        }
    }
    uint32_t counter = 1;
    for (size_t pos = 0; pos < outlen; pos += 32, ++counter) {
        size_t take = outlen - pos < 32 ? outlen - pos : 32;
        for (size_t group = 0; group < 2; ++group) {
            uint32_t state[8][4];
            for (size_t j = 0; j < 8; ++j)
                for (size_t lane = 0; lane < 4; ++lane)
                    state[j][lane] = iv[j];
            for (size_t lane = 0; lane < 4; ++lane)
                words[group][MSG / 4][lane] = counter;
            pqf_scloud_sm3_compress4(state, words[group]);
            for (size_t lane = 0; lane < 4; ++lane)
                for (size_t j = 0; j < take; ++j)
                    out[group * 4 + lane][pos + j] =
                        (uint8_t)(state[j/4][lane] >> (24-8*(j%4)));
        }
    }
    sm3_secure_zeroize(words, sizeof(words));
    return 0;
#endif
}
