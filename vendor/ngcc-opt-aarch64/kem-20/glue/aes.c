/* Preserve the submitted schedule layout; replace only ECB encryption. */
#define AES128_ECB_enc_sch pqf_frost_reference_aes128
#define AES256_ECB_enc_sch pqf_frost_reference_aes256
#include "aes_c.c"
#undef AES128_ECB_enc_sch
#undef AES256_ECB_enc_sch
