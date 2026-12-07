#include "auxfunc.h"
#include "../../sm3/xof_neon.h"
#include "../../sm3/aux_helpers.inc"
_Static_assert(sizeof(unsigned int)==4, "SM3 word ABI");
