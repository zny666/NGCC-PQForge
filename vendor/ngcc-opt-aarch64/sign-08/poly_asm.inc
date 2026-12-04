#include <stdint.h>
#undef poly_freeze
#undef poly_ntt
#undef poly_mul_mont
#undef poly_basemul_montgomery
#define poly_freeze pqf_darts_reference_poly_freeze
#define poly_ntt pqf_darts_reference_poly_ntt
#define poly_mul_mont pqf_darts_reference_poly_mul_mont
#define poly_basemul_montgomery pqf_darts_reference_poly_basemul
#include "reference/poly.inc"
#undef poly_freeze
#undef poly_ntt
#undef poly_mul_mont
#undef poly_basemul_montgomery
#define poly_freeze DARTS_NAMESPACE(poly_freeze)
#define poly_ntt DARTS_NAMESPACE(poly_ntt)
#define poly_mul_mont DARTS_NAMESPACE(poly_mul_mont)
#define poly_basemul_montgomery DARTS_NAMESPACE(poly_basemul_montgomery)

void pqf_darts_freeze(int32_t *, unsigned long, uint32_t, uint32_t);
void pqf_darts_scale(int32_t *, unsigned long, int32_t, uint32_t, uint32_t);
void pqf_darts_quartic(int32_t *, const int32_t *, const int32_t *,
                       unsigned long, const int32_t *, uint32_t, uint32_t,
                       uint32_t);

void poly_freeze(poly *a)
{
    pqf_darts_freeze(a->coeffs, N, Q, QREC);
}

void poly_ntt(poly *a)
{
    ntt(a->coeffs);
    poly_freeze(a);
}

void poly_mul_mont(poly *a)
{
    pqf_darts_scale(a->coeffs, N, MONTSQ, Q, QINV);
}

void poly_basemul_montgomery(poly *r, const poly *a, const poly *b)
{
    pqf_darts_quartic(r->coeffs, a->coeffs, b->coeffs, N / 4,
                      zetas + N / 8, Q, QINV, QREC);
}
