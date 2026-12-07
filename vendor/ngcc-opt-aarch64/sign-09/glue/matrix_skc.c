/* SPDX-License-Identifier: MIT */
#include "blas_neon.h"
#define matrix_mul_col_vec matrix_mul_col_vec_predecessor
#define quadratic_form quadratic_form_predecessor
#define matrix_mul matrix_mul_predecessor
#include "../../../ngcc/sign-09/Implementations/Digital_Signature-DOVE-x86-reference_implementation/API_PKC/Implementations/Reference_Implementation/DOVE_pkc_skc_ref/matrix.c"
#undef matrix_mul_col_vec
#undef quadratic_form
#undef matrix_mul
#include "matrix_dot.h"
#include "matrix_panel.h"
