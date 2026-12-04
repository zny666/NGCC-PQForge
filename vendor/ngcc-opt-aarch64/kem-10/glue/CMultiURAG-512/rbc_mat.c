/*
 * PQForge kem-10 CMultiURAG-512: matrix product over GF(2^181) with the PMULL
 * kernel inlined.  Everything else keeps the reference rbc_mat.c.
 */
#define PQF_ELT_LIMBS 3
#define PQF_FIELD_M 181
#define PQF_TOP_SHIFT 53
#define PQF_MOD_LOW 0xc3u
#include "../gf2x_elt.inc"

#define rbc_mat_mul rbc_mat_mul_ref
#include "../../../../ngcc/kem-10/Implementations/Reference_Implementation/CMultiURAG-512/src/rbc-181/rbc_mat.c"
#undef rbc_mat_mul

#include "../mat_fast.inc"
