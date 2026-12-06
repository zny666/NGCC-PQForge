/* C-Multi-UR-AG GF(2^m) overlay: reference rbc_elt.c included under renamed
 * product symbols; products/squares use RVV zvbc carry-less multiply
 * (field_rvv.inc + asm/gf2.S). Field size from the parameter header
 * (rbc-79/127/181). reduce/inv schedule/ABI byte-identical to reference. */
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

#if defined(RBC_79_FIELD_M)
#define PQF_BRA_M 79
#define PQF_BRA_SIZE 2
#define PQF_BRA_UR_WORDS 3
#elif defined(RBC_127_FIELD_M)
#define PQF_BRA_M 127
#define PQF_BRA_SIZE 2
#define PQF_BRA_UR_WORDS 4
#elif defined(RBC_181_FIELD_M)
#define PQF_BRA_M 181
#define PQF_BRA_SIZE 3
#define PQF_BRA_UR_WORDS 6
#else
#error "unsupported C-Multi-UR-AG field"
#endif
#include "field_rvv.inc"
