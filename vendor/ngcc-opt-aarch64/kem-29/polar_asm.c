#include "polarkem_polar.h"
#define polarkem_polar_transform pqf_polar_reference_transform
#define polarkem_polar_encode pqf_polar_reference_encode
#define polarkem_polar_decode pqf_polar_reference_decode
#if POLARKEM_N == 512
#include "../../ngcc/kem-29/Submission_Package/Implementations/Reference_Implementation/PolarKEM-128/polarkem_polar.c"
#elif POLARKEM_N == 1024
#include "../../ngcc/kem-29/Submission_Package/Implementations/Reference_Implementation/PolarKEM-256/polarkem_polar.c"
#else
#include "../../ngcc/kem-29/Submission_Package/Implementations/Reference_Implementation/PolarKEM-512/polarkem_polar.c"
#endif
#undef polarkem_polar_transform
#undef polarkem_polar_encode
#undef polarkem_polar_decode

extern void pqf_polar_transform(unsigned char *, unsigned);
void polarkem_polar_transform(unsigned char bits[POLARKEM_N])
{
    pqf_polar_transform(bits, POLARKEM_N);
}

void polarkem_polar_encode(const unsigned char mu[POLARKEM_MESSAGE_BYTES],
                          unsigned char codeword[POLARKEM_N])
{
    memset(codeword, 0, POLARKEM_N);
    for (size_t j = 0; j < POLARKEM_MESSAGE_BITS; j++)
        codeword[polarkem_info_positions[j]] = (mu[j >> 3] >> (j & 7)) & 1;
    polarkem_polar_transform(codeword);
}

void polarkem_polar_decode(const unsigned char codeword[POLARKEM_N],
                          unsigned char mu[POLARKEM_MESSAGE_BYTES])
{
    unsigned char transformed[POLARKEM_N];
    memcpy(transformed, codeword, sizeof(transformed));
    polarkem_polar_transform(transformed);
    memset(mu, 0, POLARKEM_MESSAGE_BYTES);
    for (size_t j = 0; j < POLARKEM_MESSAGE_BITS; j++)
        mu[j >> 3] |= (transformed[polarkem_info_positions[j]] & 1) << (j & 7);
}
