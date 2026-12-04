#define vdoo_optimized_evaluation pqf_ref_vdoo_evaluation
#define vdoo_verify pqf_ref_vdoo_verify
#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/vdoo_verif.c"
#undef vdoo_optimized_evaluation
#undef vdoo_verify
#include "field_bridge.h"

void vdoo_optimized_evaluation(unsigned char *y, const unsigned char *pk,
                               const unsigned char *x)
{
    uint8_t buckets[VDOO_Q][VDOO_M_BYTE] = {{0}}, unpacked[VDOO_N];
    for (int i = 0; i < VDOO_N; ++i) unpacked[i] = gfv_get_ele(x, i);
    for (int i = 0; i < VDOO_N; ++i)
        for (int j = i; j < VDOO_N; ++j) {
            unsigned t = gfv_mul(unpacked[i], unpacked[j]);
            pqf_vdoo_xor(buckets[t], pk, VDOO_M_BYTE);
            pk += VDOO_M_BYTE;
        }
    memcpy(y, buckets[1], VDOO_M_BYTE);
    for (int t = 2; t < VDOO_Q; ++t)
        pqf_madd(y, buckets[t], t, VDOO_M_BYTE);
}

int vdoo_verify(const uint8_t *digest, const uint8_t *signature, const pk_t *pk)
{
    unsigned char computed[VDOO_M], correct[VDOO_M_BYTE];
    unsigned char digest_salt[HASH_LEN + SALT_BYTES];
    memcpy(digest_salt, digest, HASH_LEN);
    memcpy(digest_salt + HASH_LEN, signature + VDOO_N_BYTE, SALT_BYTES);
    hash_msg(correct, VDOO_M_BYTE, digest_salt, sizeof(digest_salt));
    vdoo_optimized_evaluation(computed, pk->pk, signature);
    unsigned char diff = 0;
    for (int i = 0; i < VDOO_M; ++i)
        diff |= gfv_get_ele(computed, i) ^ gfv_get_ele(correct, i);
    return diff ? -1 : 0;
}
