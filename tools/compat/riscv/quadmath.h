/* Harness compatibility header for RISC-V, which has no libquadmath: there
 * long double is IEEE binary128, the format of __float128, so the type and the
 * functions ntru_solver.c uses map onto it (the Q literal suffix is accepted as
 * is). Same mapping as the aarch64 compat header; the submitted KATs pass.
 * The vendor Makefile still passes -lquadmath on non-aarch64; an empty stub
 * libquadmath.so in the harness library path satisfies it because every
 * quadmath function used here is macro-mapped to its long double equivalent. */
#ifndef NGCC_COMPAT_QUADMATH_H
#define NGCC_COMPAT_QUADMATH_H
#include <complex.h>
#include <math.h>
typedef long double __float128;
typedef _Complex long double __complex128;
#define sinq sinl
#define cosq cosl
#define crealq creall
#define cimagq cimagl
#define llroundq llroundl
#endif