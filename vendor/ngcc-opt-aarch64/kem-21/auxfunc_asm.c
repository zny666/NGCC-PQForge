/* Drop-in replacement for the ICCS auxfunc.c used by this candidate.
 *
 * The reference pseudoXOF hashes every 32-byte output block with a separate
 * single-stream SM3 compression of the same prefix.  This overlay keeps the
 * ICCS byte-level XOF contract (including padding, counter placement,
 * normalization and allocation-failure behaviour) but routes the independent
 * output blocks through the shared four-lane AArch64 SM3 kernel, and the
 * prefix through its scalar kernel.  The helpers are the ones already used by
 * kem-08/kem-11/kem-29/kem-34/kem-37/kem-39, which are differentially
 * verified against the ICCS auxfunc implementation.
 */
#include "auxfunc.h"
#include "../_shared/sm3/xof.h"
#include "../_shared/sm3/aux_helpers.inc"
_Static_assert(sizeof(unsigned int) == 4, "SM3 state requires 32-bit words");
