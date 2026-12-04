#include <stddef.h>
#include "drng.h"
_Static_assert(SEEDLEN == 55, "shared hashgen requires 440-bit state");
_Static_assert(sizeof(unsigned int) == 4, "SM3 requires 32-bit unsigned int");
_Static_assert(sizeof(DRNG_ctx) == 165, "DRNG ABI size changed");
_Static_assert(offsetof(DRNG_ctx, V) == 0, "DRNG V layout changed");
_Static_assert(offsetof(DRNG_ctx, C) == 55, "DRNG C layout changed");
_Static_assert(offsetof(DRNG_ctx, reseed_counter) == 110, "DRNG counter layout changed");
