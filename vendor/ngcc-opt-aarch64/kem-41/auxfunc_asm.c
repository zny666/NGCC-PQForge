#include "headers/auxfunc.h"
#include "../_shared/sm3/xof.h"
#include "../_shared/sm3/aux_helpers.inc"
_Static_assert(sizeof(unsigned int) == 4, "SM3 state requires 32-bit words");
