#define rbc_elt_mul rbc_elt_mul_ref
#define rbc_elt_sqr rbc_elt_sqr_ref
#define rbc_elt_ur_mul rbc_elt_ur_mul_ref
#define rbc_elt_ur_sqr rbc_elt_ur_sqr_ref
#define rbc_elt_inv rbc_elt_inv_ref
#define rbc_elt_nth_root rbc_elt_nth_root_ref
#include "../../../../ngcc/kem-06/Implementations/Reference_Implementation/BRA-256/src/rbc-83/rbc_elt.c"
#undef rbc_elt_mul
#undef rbc_elt_sqr
#undef rbc_elt_ur_mul
#undef rbc_elt_ur_sqr
#undef rbc_elt_inv
#undef rbc_elt_nth_root

#define PQF_BRA_M 83
#define PQF_BRA_UR_WORDS 3
#define PQF_BRA_MUL pqf_bra83_mul
#define PQF_BRA_SQR pqf_bra83_sqr
#define PQF_BRA_UR_MUL pqf_bra83_ur_mul
#define PQF_BRA_UR_SQR pqf_bra83_ur_sqr
#include "../field.inc"
