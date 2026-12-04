/*
 * PQForge kem-10 CMultiURAG-256: q-polynomial hot kernels over GF(2^127) with
 * the PMULL field product inlined.  Everything else keeps the reference
 * qpoly.c implementation.
 */
#define PQF_ELT_LIMBS 2
#define PQF_FIELD_M 127
#define PQF_TOP_SHIFT 63
#define PQF_MOD_LOW 0x3u
#include "../gf2x_elt.inc"

#define rbc_qpoly_scalar_mul rbc_qpoly_scalar_mul_ref
#define rbc_qpoly_qexp rbc_qpoly_qexp_ref
#define rbc_qpoly_add rbc_qpoly_add_ref
#include "../../../../ngcc/kem-10/Implementations/Reference_Implementation/CMultiURAG-256/src/qpoly.c"
#undef rbc_qpoly_scalar_mul
#undef rbc_qpoly_qexp
#undef rbc_qpoly_add

#include "../qpoly_fast.inc"
