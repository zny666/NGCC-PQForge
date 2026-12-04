/* Test-only frozen-source oracle. Never linked into the optimized modules. */
#define poly_mul_basebackend_ref oracle_poly_mul
#define matvec_basebackend_ref oracle_matvec
#define matTvec_basebackend_ref oracle_matTvec
#define dot_basebackend_ref oracle_dot
#include "../../../ngcc/kem-21/Implementations/Reference_Implementation/MAMBA-Viper-128/viper_arith.c"

void oracle_conv64(uint16_t *out, const uint16_t *a, const uint16_t *b)
{
    karatsuba_simple(a, b, out);
    out[127] = 0;
}
