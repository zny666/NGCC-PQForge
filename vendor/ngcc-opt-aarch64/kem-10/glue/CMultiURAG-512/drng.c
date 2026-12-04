#include <stddef.h>
#include "drng.h"
_Static_assert(SEEDLEN == 55, "SM3 DRNG SEEDLEN");
_Static_assert(sizeof(unsigned int) == 4, "SM3 word ABI");
_Static_assert(sizeof(DRNG_ctx) == 165, "DRNG state ABI");
_Static_assert(offsetof(DRNG_ctx, V) == 0, "DRNG V ABI");
_Static_assert(offsetof(DRNG_ctx, C) == 55, "DRNG C ABI");
_Static_assert(offsetof(DRNG_ctx, reseed_counter) == 110, "DRNG counter ABI");
#include "../../../_shared/sm3/xof.h"
#include "../../../_shared/sm3/drng_batch.h"
#define get_random_number pqf_drng_generate_ref
#include "../../../_shared/sm3/drng_helpers.inc"
#undef get_random_number
#include "../drng_fast.inc"
