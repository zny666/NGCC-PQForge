#include <stddef.h>
#include <stdint.h>
#include "params.h"
#include "drng.h"
#include "wotsx1.h"

#if !defined(__aarch64__) || !defined(__ARM_FEATURE_SHA3)
#error "Alpha batch integration requires native AArch64 SHA3"
#endif
_Static_assert(SPX_N == 64 && SPX_WOTS_LEN == 101, "512s chain shape");
_Static_assert(SPX_ADDR_BYTES == 32 && SPX_MAX_WOTS_W == 36, "512s address/base shape");
_Static_assert(sizeof(uint32_t) == 4, "raw address word ABI");
_Static_assert(sizeof(((struct leaf_info_x1 *)0)->leaf_addr) == 32, "leaf address ABI");
_Static_assert(sizeof(((struct leaf_info_x1 *)0)->pk_addr) == 32, "PK address ABI");
_Static_assert(sizeof(DRNG_ctx) == 165 && offsetof(DRNG_ctx, C) == 55 &&
               offsetof(DRNG_ctx, reseed_counter) == 110, "shared DRNG ABI");
