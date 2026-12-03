/* FIPS 202 byte API for the retained native Frost profiles, not API_PKC SM3. */
#include <stdint.h>
#include <string.h>

void pqf_frost_keccak(uint64_t state[25]);
void pqf_frost_keccak2(uint64_t state[25][2]);
int pqf_frost_keccak8_squeeze(uint64_t state[25][8], uint8_t *, size_t, size_t);

/* Public A expansion: eight LE16(row) || seed streams in 512-bit SME lanes. */
void pqf_frost_shake_rows8(uint16_t *out, size_t n, const uint8_t *seed,
                           size_t seed_bytes, unsigned row)
{
    uint64_t state[25][8] = {{0}};
    uint8_t input[8][168] = {{0}};
    for (size_t k = 0; k < 8; ++k) {
        input[k][0] = (uint8_t)(row + k);
        input[k][1] = (uint8_t)((row + k) >> 8);
        memcpy(input[k] + 2, seed, seed_bytes);
        input[k][seed_bytes + 2] = 0x1f;
        input[k][167] = 0x80;
        for (size_t i = 0; i < 21; ++i)
            memcpy(&state[i][k], input[k] + 8*i, 8);
    }
    size_t bytes = 2 * n, blocks = (bytes + 167) / 168;
    uint64_t squeezed[blocks][21][8];
    if (pqf_frost_keccak8_squeeze(state, (uint8_t *)squeezed, bytes, blocks) == 0) {
        for (size_t b = 0; b < blocks; ++b) {
            size_t remaining = bytes - b*168;
            size_t words = remaining >= 168 ? 21 : remaining / 8;
            for (size_t k = 0; k < 8; ++k) {
                uint8_t *dest = (uint8_t *)(out + k*n) + b*168;
                for (size_t i = 0; i < words; ++i)
                    memcpy(dest + i*8, &squeezed[b][i][k], 8);
                if (remaining < 168 && remaining % 8)
                    memcpy(dest + words*8, &squeezed[b][words][k], remaining % 8);
            }
        }
        return;
    }
    /* The SME kernel rejects non-512-bit streaming vectors before touching state. */
    for (size_t k = 0; k < 8; k += 2) {
        uint64_t pair[25][2];
        for (size_t i = 0; i < 25; ++i) {
            pair[i][0] = state[i][k];
            pair[i][1] = state[i][k+1];
        }
        for (size_t b = 0; b < blocks; ++b) {
            pqf_frost_keccak2(pair);
            for (size_t i = 0; i < 21 && b*168 + i*8 < bytes; ++i) {
                size_t offset = b*168 + i*8;
                size_t take = bytes - offset < 8 ? bytes - offset : 8;
                memcpy((uint8_t *)(out + k*n) + offset, &pair[i][0], take);
                memcpy((uint8_t *)(out + (k+1)*n) + offset, &pair[i][1], take);
            }
        }
    }
}

static void xof(unsigned char *out, unsigned long long outlen,
                const unsigned char *in, unsigned long long inlen, unsigned rate)
{
    uint64_t state[25] = {0};
    uint8_t *bytes = (uint8_t *)state;
    while (inlen >= rate) {
        for (unsigned i = 0; i < rate; ++i)
            bytes[i] ^= in[i];
        pqf_frost_keccak(state);
        in += rate;
        inlen -= rate;
    }
    for (unsigned i = 0; i < inlen; ++i)
        bytes[i] ^= in[i];
    bytes[inlen] ^= 0x1f;
    bytes[rate - 1] ^= 0x80;
    while (outlen) {
        pqf_frost_keccak(state);
        size_t count = outlen < rate ? (size_t)outlen : rate;
        memcpy(out, state, count);
        out += count;
        outlen -= count;
    }
    volatile uint64_t *wipe = state;
    for (unsigned i = 0; i < 25; ++i)
        wipe[i] = 0;
}

void shake128(unsigned char *out, unsigned long long outlen,
               const unsigned char *in, unsigned long long inlen)
{
    xof(out, outlen, in, inlen, 168);
}

void shake256(unsigned char *out, unsigned long long outlen,
               const unsigned char *in, unsigned long long inlen)
{
    xof(out, outlen, in, inlen, 136);
}
