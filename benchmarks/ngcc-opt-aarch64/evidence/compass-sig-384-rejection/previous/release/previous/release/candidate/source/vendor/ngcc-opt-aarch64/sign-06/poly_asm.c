#include "poly.h"
#include "reduce.h"
#undef poly_pointwise_montgomery
#define poly_pointwise_montgomery pqf_compass_reference_pointwise
#include "poly_reference.inc"
#undef poly_pointwise_montgomery
#define poly_pointwise_montgomery COMPASS_SIG_NAMESPACE(poly_pointwise_montgomery)

void pqf_compass_pointwise(int32_t *, const int32_t *, const int32_t *,
                           unsigned long, uint32_t, uint32_t);

void poly_pointwise_montgomery(poly *c, const poly *a, const poly *b)
{
    pqf_compass_pointwise(c->coeffs, a->coeffs, b->coeffs, N, Q, QINV);
}
