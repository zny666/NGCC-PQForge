/* Shared four-lane SM3 kernels: pqf_sm3_compress (scalar, arbitrary block
 * count) and pqf_sm3_compress4 (four independent states).  No SM3 hardware
 * instructions; the vector kernel uses SHA3 eor3. */
#include "../../_shared/sm3/kernel.inc"
