#include "target.h"
#include "reduce.h"

int32_t pqf_aigis_reject_uniform(int32_t *, int32_t *, int32_t,
                                const uint8_t *, int32_t);
int32_t pqf_aigis_rej_eta1(int32_t *, int32_t *, int32_t,
                          const uint8_t *, int32_t);
int32_t pqf_aigis_rej_eta5(int32_t *, int32_t *, int32_t,
                          const uint8_t *, int32_t);
#define PQF_AIGIS_ASM 1
#define poly_pointwise_invmontgomery pqf_aigis_reference_pointwise
#include "reference/poly.inc"
#undef poly_pointwise_invmontgomery

void pqf_aigis_pointwise(int32_t *, const int32_t *, const int32_t *,
                         unsigned long, uint32_t, uint32_t);

void poly_pointwise_invmontgomery(poly *c, const poly *a, const poly *b)
{
    pqf_aigis_pointwise(c->coeffs, a->coeffs, b->coeffs,
                        PARAM_N, PARAM_Q, QINV);
}
