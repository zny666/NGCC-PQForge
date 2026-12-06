/* MAMBA-Frost AES overlay: reference aes_c.c included under renamed ECB
 * symbols (schedule layout, key expansion, free unchanged); the two ECB
 * encryption entry points use RVV zvkned (asm/aes_ecb.S, 8 blocks/iter).
 * AES-128 Nr=10 (176B schedule), AES-256 Nr=14 (240B schedule). */
#include <stddef.h>
#include <stdint.h>
extern void pqf_aes128_ecb(const uint8_t *pt, size_t blocks, const uint8_t *sch, uint8_t *ct);
extern void pqf_aes256_ecb(const uint8_t *pt, size_t blocks, const uint8_t *sch, uint8_t *ct);
#define AES128_ECB_enc_sch pqf_frost_ref_aes128
#define AES256_ECB_enc_sch pqf_frost_ref_aes256
#include "aes_c.c"
#undef AES128_ECB_enc_sch
#undef AES256_ECB_enc_sch

void AES128_ECB_enc_sch(const uint8_t *plaintext, const size_t plaintext_len,
                        const uint8_t *schedule, uint8_t *ciphertext)
{
    pqf_aes128_ecb(plaintext, plaintext_len / 16, schedule, ciphertext);
}

void AES256_ECB_enc_sch(const uint8_t *plaintext, const size_t plaintext_len,
                        const uint8_t *schedule, uint8_t *ciphertext)
{
    pqf_aes256_ecb(plaintext, plaintext_len / 16, schedule, ciphertext);
}
