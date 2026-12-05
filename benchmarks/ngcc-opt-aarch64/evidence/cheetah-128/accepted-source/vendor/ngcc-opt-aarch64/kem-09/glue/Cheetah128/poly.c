#include <stddef.h>
#include <stdint.h>

__attribute__((visibility("hidden")))
void pqf_cheetah128_reference_noise(const uint8_t *, int16_t *, size_t);
#define sample_noise_vector pqf_cheetah128_reference_noise
#include "../../../../ngcc/kem-09/Implementations/Reference_Implementation/Cheetah128/poly.c"
#undef sample_noise_vector

void sample_noise_vector(const uint8_t *buf, int16_t *noisevec, size_t len)
{
    for (size_t i = 0; i < len; ++i) {
        size_t bit = 10 * i;
        size_t byte = bit >> 3;
        unsigned window = ((unsigned)buf[byte] |
                           ((unsigned)buf[byte + 1] << 8)) >> (bit & 7);
        noisevec[i] = __builtin_popcount(window & 31) -
                      __builtin_popcount((window >> 5) & 31);
    }
}
