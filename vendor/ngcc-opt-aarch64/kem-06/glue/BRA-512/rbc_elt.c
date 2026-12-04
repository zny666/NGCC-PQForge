#define rbc_elt_mul rbc_elt_mul_ref
#define rbc_elt_sqr rbc_elt_sqr_ref
#define rbc_elt_ur_mul rbc_elt_ur_mul_ref
#define rbc_elt_ur_sqr rbc_elt_ur_sqr_ref
#define rbc_elt_inv rbc_elt_inv_ref
#define rbc_elt_nth_root rbc_elt_nth_root_ref
#include "../../../../ngcc/kem-06/Implementations/Reference_Implementation/BRA-512/src/rbc-127/rbc_elt.c"
#undef rbc_elt_mul
#undef rbc_elt_sqr
#undef rbc_elt_ur_mul
#undef rbc_elt_ur_sqr
#undef rbc_elt_inv
#undef rbc_elt_nth_root

#define PQF_BRA_M 127
#define PQF_BRA_UR_WORDS 4
#define PQF_BRA_MUL pqf_bra127_mul
#define PQF_BRA_SQR pqf_bra127_sqr
#define PQF_BRA_UR_MUL pqf_bra127_ur_mul
#define PQF_BRA_UR_SQR pqf_bra127_ur_sqr
#include "../field.inc"
