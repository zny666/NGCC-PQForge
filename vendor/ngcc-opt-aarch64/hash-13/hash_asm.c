#define CryptHash pqf_reference_CryptHash
#include "CryptHash_AlgorithmInstance.c"
#undef CryptHash

extern void pqf_juzi_permute(uint8_t *, const uint8_t *);

static void update(uint8_t *state, const uint8_t *block, const uint8_t *rc)
{
    uint8_t old[256];
    if (DIGEST_BIT_LENGTH == 1024) memcpy(old, state, 256);
    for (unsigned i = 0; i < 64; ++i) {
        state[i] ^= block[i];
        state[128 + i] ^= block[64 + i];
    }
    pqf_juzi_permute(state, rc);
    if (DIGEST_BIT_LENGTH == 1024)
        for (unsigned i = 64; i < 128; ++i) {
            state[i] ^= old[i];
            state[128 + i] ^= old[128 + i];
        }
}

int CryptHash(int bits, const unsigned char *msg, unsigned long long len,
              unsigned char *digest)
{
    uint64_t rc[8] = {
        UINT64_C(0x243f6a8885a308d3), UINT64_C(0x13198a2e03707344),
        UINT64_C(0xa4093822299f31d0), UINT64_C(0x082efa98ec4e6c89),
        UINT64_C(0x452821e638d01377), UINT64_C(0xbe5466cf34e90c6c),
        UINT64_C(0xc0ac29b7c97c50dd), UINT64_C(0x3f84d5b5b5470917)
    };
    uint8_t constants[6][64], state[256] = {0}, block[128] = {0};
    if (bits != DIGEST_BIT_LENGTH) return 1;
    if (!digest) return 2;
    if (!msg && len) return 3;
    for (unsigned g = 0; g < 6; ++g)
        for (unsigned j = 0; j < 8; ++j) {
            juzi_store64_be(constants[g] + 8 * j, rc[j]);
            rc[j] = juzi_rotl64(rc[j], 3) ^ juzi_rotl64(rc[j], 7) ^ juzi_rotl64(rc[j], 12);
        }
    state[0] = bits >> 8;
    state[1] = bits & 255;
    update(state, block, &constants[0][0]);
    for (uint64_t i = 0; i < juzi_data_block_count(len); ++i) {
        juzi_make_data_block(msg, len, i, block);
        update(state, block, &constants[0][0]);
    }
    juzi_make_length_block(len, block);
    update(state, block, &constants[0][0]);
    if (bits == 512) {
        memcpy(digest, state, 64);
    } else {
        memcpy(digest, state + 64, 64);
        memcpy(digest + 64, state + 192, 64);
    }
    return 0;
}
