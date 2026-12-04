/*
 * PQForge kem-10 CMultiURAG-256: matrix product over GF(2^127) with the PMULL
 * kernel inlined.  Everything else keeps the reference rbc_mat.c.
 */
#define PQF_ELT_LIMBS 2
#define PQF_FIELD_M 127
#define PQF_TOP_SHIFT 63
#define PQF_MOD_LOW 0x3u
#include "../gf2x_elt.inc"

#define rbc_mat_mul rbc_mat_mul_ref
#include "../../../../ngcc/kem-10/Implementations/Reference_Implementation/CMultiURAG-256/src/rbc-127/rbc_mat.c"
#undef rbc_mat_mul

#include "../mat_fast.inc"
