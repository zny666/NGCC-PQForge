/* Eight public A-row streams in 512-bit streaming vectors, one CPU thread. */
#include "hash.h"
#include "scloudplus_param_common.h"
#include <string.h>

int pqf_scloud_keccak8(uint64_t s[25][8]);
int pqf_scloud_keccak8_squeeze(uint64_t s[25][8], uint8_t *, size_t, size_t);
void pqf_scloud_shake128x2(uint8_t *, uint8_t *, size_t,
                         const uint8_t *, const uint8_t *, size_t);

void pqf_scloud_shake128x8(uint8_t *out, size_t stride, size_t n,
                         const uint8_t *seed, uint32_t row)
{
    uint64_t state[25][8] = {{0}};
    uint8_t input[8][scloudplus_seedA_bytes + 4];
    for (size_t k = 0; k < 8; ++k) {
        uint8_t block[SHAKE128_RATE] = {0};
        memcpy(input[k], seed, scloudplus_seedA_bytes);
        for (size_t j = 0; j < 4; ++j)
            input[k][scloudplus_seedA_bytes+j] = (uint8_t)((row+k) >> (8*j));
        memcpy(block, input[k], sizeof(input[k]));
        block[sizeof(input[k])] = 0x1f;
        block[SHAKE128_RATE-1] = 0x80;
        for (size_t i = 0; i < SHAKE128_RATE/8; ++i)
            memcpy(&state[i][k], block+8*i, 8);
    }
    /* The private matrix caller provides ceil(n/rate)*rate bytes per row. */
    if (n == 0) return;
    size_t blocks = (n+SHAKE128_RATE-1)/SHAKE128_RATE;
    uint64_t squeezed[blocks][SHAKE128_RATE/8][8];
    if (pqf_scloud_keccak8_squeeze(state, (uint8_t *)squeezed, stride, blocks)) {
        for (size_t k = 0; k < 8; k += 2)
            pqf_scloud_shake128x2(out+k*stride, out+(k+1)*stride, n,
                                 input[k], input[k+1], sizeof(input[k]));
        return;
    }
    for (size_t b = 0; b < blocks; ++b)
        for (size_t k = 0; k < 8; ++k)
            for (size_t i = 0; i < SHAKE128_RATE/8; ++i)
                memcpy(out+k*stride+b*SHAKE128_RATE+8*i, &squeezed[b][i][k], 8);
}
