#include "original/matrixmod.h"

static void pqf_scalar_mul(Fq *, const Fq *, const Fq *, int);
static void pqf_scalar_vec(Fq *, const Fq *, const Fq *, int);
static void pqf_scalar_transpose_vec(Fq *, const Fq *, const Fq *, int);
static void pqf_scalar_combination(Fq *, const Fq *, const Fq *, int, int);
#define pmod_mat_mul pqf_scalar_mul
#define pmod_mat_vec_mul pqf_scalar_vec
#define pmod_mat_transpose_vec_mul pqf_scalar_transpose_vec
#define pmod_mat_linear_combination pqf_scalar_combination
#include "original/matrixmod.c"
#undef pmod_mat_mul
#undef pmod_mat_vec_mul
#undef pmod_mat_transpose_vec_mul
#undef pmod_mat_linear_combination

#include "neon40.h"
