/* BRQC GF(2^m) field overlay: reference rbc_elt.c replaced by the verified
 * field ABI (gf2_elt_rvv.inc) with RVV zvbc carry-less multiply (asm/gf2.S)
 * and Itoh-Tsujii inversion. The reference bit-serial shift-and-XOR multiply
 * and naive (M-2)-step inversion are the hotspots; reduction folds and all
 * serialization/sampling ABI are byte-identical to the reference.
 * Field size selected by the parameter's rbc_elt.h (RBC_127/163/229). */
#include "rbc_elt.h"
#include <string.h>
#include <stdio.h>
#include <inttypes.h>

#if defined(RBC_127_ELT_SIZE)
#define RBC_ELT_SIZE RBC_127_ELT_SIZE
#define RBC_ELT_UR_SIZE RBC_127_ELT_UR_SIZE
#define RBC_ELT_UINT8_SIZE RBC_127_ELT_UINT8_SIZE
#define RBC_ELT_MASK RBC_127_ELT_MASK
#define RBC_FIELD_M RBC_127_FIELD_M
#define RBC_ELT_SQR_TABLE RBC_127_SQR_LOOKUP_TABLE
#elif defined(RBC_163_ELT_SIZE)
#define RBC_ELT_SIZE RBC_163_ELT_SIZE
#define RBC_ELT_UR_SIZE RBC_163_ELT_UR_SIZE
#define RBC_ELT_UINT8_SIZE RBC_163_ELT_UINT8_SIZE
#define RBC_ELT_MASK RBC_163_ELT_MASK
#define RBC_FIELD_M RBC_163_FIELD_M
#define RBC_ELT_SQR_TABLE RBC_163_SQR_LOOKUP_TABLE
#elif defined(RBC_229_ELT_SIZE)
#define RBC_ELT_SIZE RBC_229_ELT_SIZE
#define RBC_ELT_UR_SIZE RBC_229_ELT_UR_SIZE
#define RBC_ELT_UINT8_SIZE RBC_229_ELT_UINT8_SIZE
#define RBC_ELT_MASK RBC_229_ELT_MASK
#define RBC_FIELD_M RBC_229_FIELD_M
#define RBC_ELT_SQR_TABLE RBC_229_SQR_LOOKUP_TABLE
#else
#error "unsupported BRQC field"
#endif

#include "gf2_elt_rvv.inc"
