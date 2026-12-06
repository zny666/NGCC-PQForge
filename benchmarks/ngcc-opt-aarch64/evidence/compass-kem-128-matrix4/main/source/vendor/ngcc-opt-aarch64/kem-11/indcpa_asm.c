#include <stddef.h>
#include <stdint.h>
#include <string.h>
#include "params.h"
#include "indcpa.h"
#include "polyvec.h"
#include "poly.h"
#include "ntt.h"
#include "symmetric.h"

#include "matrix_stream.h"

/* Reuse the complete submission implementation, including every sampling
 * boundary, serialization, seed/nonce order and protocol operation.
 * Only its local matrix XOF storage and calls are substituted.
 */
#undef xof_absorb
#undef xof_squeezeblocks
#define xof_state pqf_compass_matrix_stream
#define xof_absorb pqf_compass_matrix_absorb
#define xof_squeezeblocks pqf_compass_matrix_squeeze
#include "../../ngcc/kem-11/Implementations and Test_Vectors/Implementations/Reference_Implementation/COMPASS-KEM-128/indcpa.c"
