#include "poly.h"
#include "arithmetic.h"

/* Retain the actual per-parameter packing and decoding, including truncations. */
#if SCABBARD_N == 64
#include "poly64.inc"
#elif SCABBARD_N == 128
#include "poly128.inc"
#elif SCABBARD_N == 256
#include "poly256.inc"
#else
#error Unsupported Scabbard degree
#endif

_Static_assert(N_SM_16 == 16 || N_SM_16 == 32 || N_SM_16 == 64,
               "Scabbard convolution size");
_Static_assert(N_SM_16_RES == 2 * N_SM_16 - 1, "Exact accumulator stride");

void poly_TC_evaluate(uint16_t out[3][3][N_SM_16], const poly *in)
{
    /* The evaluation buffer never aliases the source polynomial. */
    pqf_scabbard_eval(&out[0][0][0], in->coeffs, N_SM_16);
}

void poly_TC_pointwise_acc(uint16_t acc[3][3][N_SM_16_RES],
                           const uint16_t a[3][3][N_SM_16],
                           const uint16_t b[3][3][N_SM_16])
{
#if SCABBARD_N == 64
    pqf_scabbard_pointacc16(&acc[0][0][0], &a[0][0][0], &b[0][0][0]);
#else
    for (unsigned j = 0; j < 3; ++j) {
        for (unsigned k = 0; k < 3; ++k) {
#if SCABBARD_N == 128
            pqf_scabbard_rollrow32(&acc[j][k][0], &a[j][k][0], &b[j][k][0]);
#else
            pqf_scabbard_rollrow64(&acc[j][k][0], &a[j][k][0], &b[j][k][0]);
#endif
        }
    }
#endif
}

void poly_TC_interpolate(poly *out,
                         const uint16_t acc[3][3][N_SM_16_RES])
{
    uint16_t w[3][N_SM_RES] = {{0}};
    uint16_t product[2 * SCABBARD_N] = {0};
    for (unsigned j = 0; j < 3; ++j)
        pqf_scabbard_merge(w[j], acc[j][0], acc[j][1], acc[j][2],
                           N_SM_16_RES, N_SM_16);
    pqf_scabbard_merge(product, w[0], w[1], w[2], N_SM_RES, N_SM);
    pqf_scabbard_fold(out->coeffs, product, SCABBARD_N);
}
