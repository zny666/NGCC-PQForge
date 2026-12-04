#include "kernels.h"
#include "params.h"

#if Q != 8191 || (N != 12 && N != 16 && N != 20 && N != 24)
#error Unsupported LoongKEM arithmetic contract
#endif

/* All four reference poly.c files are identical. Keep their sampling,
 * serialization and public loop ordering; replace only their leaf kernels. */
#include "poly_reference.inc"
