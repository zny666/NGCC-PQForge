#include "headers/drng.h"
#if SEEDLEN != 55
#error "Shared SM3 DRNG requires SEEDLEN=55"
#endif
_Static_assert(sizeof(unsigned int) == 4, "SM3 state requires 32-bit words");
_Static_assert(sizeof(DRNG_ctx) == 165, "DRNG state ABI changed");
#include "../_shared/sm3/xof.h"
#include "../_shared/sm3/drng_batch.h"
#include "../_shared/sm3/drng_helpers.inc"
