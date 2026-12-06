/* Reuse the frozen schedule/clear implementation, replace its CTR hot path. */
#define AES128_CTR_zero_sch pqf_scloud_unused_neon_ctr
#include "neon/aes_armcrypto.c"
#undef AES128_CTR_zero_sch
