#include "drng.h"
#if SEEDLEN != 55
#error "SM3 requires SEEDLEN=55"
#endif
_Static_assert(sizeof(DRNG_ctx)==165, "DRNG ABI");
#include "../../sm3/xof.h"
#include "../../sm3/drng_batch.h"
#include "../../sm3/drng_helpers.inc"
