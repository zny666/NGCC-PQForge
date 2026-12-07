#define rbc_elt_mul pqf_ref_rbc_elt_mul
#define rbc_elt_sqr pqf_ref_rbc_elt_sqr
#define rbc_elt_inv pqf_ref_rbc_elt_inv
#define rbc_elt_qpow_2exp pqf_ref_rbc_elt_qpow_2exp
#define rbc_elt_nth_root pqf_ref_rbc_elt_nth_root
#include "../../../ngcc/kem-03/Implementations/Reference_Implementation/Loong-Block-ms-384/lib/rbc-83/rbc_elt.c"
#undef rbc_elt_mul
#undef rbc_elt_sqr
#undef rbc_elt_inv
#undef rbc_elt_qpow_2exp
#undef rbc_elt_nth_root
#include "field_pmull.inc"
