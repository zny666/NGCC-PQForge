/*
 * PQForge kem-10 CMultiURAG-512: replace the bit-serial GF(2^181) product with
 * a PMULL carry-less multiply plus sparse-modulus reduction.  All other field
 * entry points keep the reference implementation, whose semantics (and KAT
 * outputs) are unchanged.
 */
#define PQF_ELT_LIMBS 3
#define PQF_FIELD_M 181
#define PQF_TOP_SHIFT 53
#define PQF_MOD_LOW 0xc3u

#define rbc_elt_mul rbc_elt_mul_ref
#define rbc_elt_sqr rbc_elt_sqr_ref
#define rbc_elt_inv rbc_elt_inv_ref
#define rbc_elt_nth_root rbc_elt_nth_root_ref
#include "../../../../ngcc/kem-10/Implementations/Reference_Implementation/CMultiURAG-512/src/rbc-181/rbc_elt.c"
#undef rbc_elt_mul
#undef rbc_elt_sqr
#undef rbc_elt_inv
#undef rbc_elt_nth_root

#include "../gf2x_elt.inc"

void rbc_elt_mul(rbc_elt o, const rbc_elt e1, const rbc_elt e2)
{
    uint64_t r[PQF_L];
    pqf_mul_low(r, e1, e2);
    for (int i = 0; i < PQF_L; ++i)
        o[i] = r[i];
}

void rbc_elt_sqr(rbc_elt o, const rbc_elt e)
{
    uint64_t r[PQF_L];
    pqf_sqr_low(r, e);
    for (int i = 0; i < PQF_L; ++i)
        o[i] = r[i];
}

void rbc_elt_inv(rbc_elt o, const rbc_elt e)
{
    uint64_t r[PQF_L];
    pqf_inv_low(r, e);
    for (int i = 0; i < PQF_L; ++i)
        o[i] = r[i];
}

void rbc_elt_nth_root(rbc_elt o, const rbc_elt e, uint32_t n)
{
    uint64_t r[PQF_L];
    pqf_nth_root_low(r, e, n);
    for (int i = 0; i < PQF_L; ++i)
        o[i] = r[i];
}
