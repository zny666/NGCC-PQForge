/* BRA GF(2^m) overlay: reference rbc_elt.c included under renamed product
 * symbols; the four product/square entry points use RVV zvbc carry-less
 * multiply (field_rvv.inc + asm/gf2.S). Field size from the parameter header
 * (rbc-67/83/127, all 2-limb). reduce/inv schedule/ABI byte-identical. */
#include <string.h>
#include <stdint.h>
#define rbc_elt_mul rbc_elt_mul_ref
#define rbc_elt_sqr rbc_elt_sqr_ref
#define rbc_elt_ur_mul rbc_elt_ur_mul_ref
#define rbc_elt_ur_sqr rbc_elt_ur_sqr_ref
#define rbc_elt_inv rbc_elt_inv_ref
#define rbc_elt_nth_root rbc_elt_nth_root_ref
#include "rbc_elt.c"
#undef rbc_elt_mul
#undef rbc_elt_sqr
#undef rbc_elt_ur_mul
#undef rbc_elt_ur_sqr
#undef rbc_elt_inv
#undef rbc_elt_nth_root

#if defined(RBC_67_FIELD_M)
#define PQF_BRA_M 67
#define PQF_BRA_SIZE 2
#define PQF_BRA_UR_WORDS 3
#elif defined(RBC_83_FIELD_M)
#define PQF_BRA_M 83
#define PQF_BRA_SIZE 2
#define PQF_BRA_UR_WORDS 3
#elif defined(RBC_127_FIELD_M)
#define PQF_BRA_M 127
#define PQF_BRA_SIZE 2
#define PQF_BRA_UR_WORDS 4
#else
#error "unsupported BRA field"
#endif
#include "field_rvv.inc"
