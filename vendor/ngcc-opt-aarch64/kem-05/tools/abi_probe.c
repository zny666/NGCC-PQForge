#include <stdio.h>
#include "guard.h"
#include "ntl.h"
#include <openssl/evp.h>
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_sm3_compress4(uint32_t [8][4], const uint32_t [16][4]);
typedef void (*operation_t)(uint8_t *, const uint8_t *, const uint8_t *);
int bike_abi_call(uint8_t *, const uint8_t *, const uint8_t *, operation_t);

static void inverse(uint8_t *out, const uint8_t *in, const uint8_t *unused)
{
    (void)unused;
    ntl_mod_inv(out, in);
}

static void split(uint8_t *out, const uint8_t *in, const uint8_t *other)
{
    ntl_split_polynomial(out, (uint8_t *)other, in);
}

static void sm3_single(uint8_t *out, const uint8_t *in, const uint8_t *unused)
{
    (void)unused;
    pqf_sm3_compress((unsigned int *)out, in, 1);
}

static void sm3_four(uint8_t *out, const uint8_t *in, const uint8_t *unused)
{
    (void)unused;
    pqf_sm3_compress4((uint32_t (*)[4])out, (const uint32_t (*)[4])in);
}

static void sm3_abi(int end)
{
    static const uint32_t iv[8] = {
        0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
        0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e
    };
    guard_t state = guarded(128, end), words = guarded(256, end);
    guard_t single = guarded(32, end), block = guarded(64, end);
    uint8_t expected[4][32];
    uint32_t (*s)[4] = (uint32_t (*)[4])state.p;
    uint32_t (*w)[4] = (uint32_t (*)[4])words.p;
    for (unsigned lane = 0; lane < 4; ++lane) {
        uint8_t msg[3] = {'a', 'b', (uint8_t)('c' + lane)};
        unsigned len = 0;
        require(EVP_Digest(msg, sizeof(msg), expected[lane], &len,
                           EVP_sm3(), NULL) == 1 && len == 32);
        memset(block.p, 0, block.len);
        memcpy(block.p, msg, sizeof(msg));
        block.p[3] = 0x80; block.p[63] = 24;
        for (unsigned k = 0; k < 8; ++k) s[k][lane] = iv[k];
        for (unsigned k = 0; k < 16; ++k) {
            const uint8_t *p = block.p + 4 * k;
            w[k][lane] = (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
                         (uint32_t)p[2] << 8 | p[3];
        }
    }
    uint8_t input_copy[256];
    memcpy(input_copy, words.p, sizeof(input_copy));
    require(bike_abi_call(state.p, words.p, NULL, sm3_four) == 0);
    require(memcmp(words.p, input_copy, sizeof(input_copy)) == 0);
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned k = 0; k < 8; ++k)
            for (unsigned byte = 0; byte < 4; ++byte)
                require((uint8_t)(s[k][lane] >> (24 - 8 * byte)) ==
                        expected[lane][4 * k + byte]);
    memcpy(single.p, iv, sizeof(iv));
    require(bike_abi_call(single.p, block.p, NULL, sm3_single) == 0);
    for (unsigned k = 0; k < 8; ++k)
        for (unsigned byte = 0; byte < 4; ++byte)
            require((uint8_t)(((uint32_t *)single.p)[k] >> (24 - 8 * byte)) ==
                    expected[3][4 * k + byte]);
    guard_free(state); guard_free(words); guard_free(single); guard_free(block);
}

int main(void)
{
    for (int end = 0; end < 2; ++end) {
        guard_t a = guarded(R_SIZE, end), b = guarded(R_SIZE, end);
        guard_t c = guarded(R_SIZE, end), e = guarded(N_SIZE, end);
        memset(a.p, 0, R_SIZE); a.p[0] = 1;
        memset(b.p, 0x55, R_SIZE);
        require(bike_abi_call(c.p, a.p, b.p, ntl_mod_mul) == 0);
        b.p[R_SIZE - 1] &= (uint8_t)((1U << (R_BITS % 8)) - 1);
        require(memcmp(c.p, b.p, R_SIZE) == 0);
        require(bike_abi_call(c.p, a.p, b.p, ntl_add) == 0);
        require(c.p[0] == (uint8_t)(b.p[0] ^ 1));
        require(memcmp(c.p + 1, b.p + 1, R_SIZE - 1) == 0);
        require(bike_abi_call(c.p, a.p, b.p, inverse) == 0);
        require(c.p[0] == 1);
        for (size_t i = 1; i < R_SIZE; ++i) require(c.p[i] == 0);
        memset(e.p, 0, N_SIZE);
        e.p[0] = 1;
        e.p[R_BITS / 8] |= (uint8_t)(1U << (R_BITS % 8));
        require(bike_abi_call(c.p, e.p, b.p, split) == 0);
        require(c.p[0] == 1 && b.p[0] == 1);
        for (size_t i = 1; i < R_SIZE; ++i)
            require(c.p[i] == 0 && b.p[i] == 0);
        guard_free(a); guard_free(b); guard_free(c); guard_free(e);
        sm3_abi(end);
    }
    puts("ABI_GUARD_PASS");
    return 0;
}
