#include "poly.h"
#undef poly_reduce
#undef poly_caddq
#undef poly_add
#undef poly_sub
#undef poly_shiftl
#undef poly_pointwise_montgomery
#define poly_reduce DILITHIUM_NAMESPACE(pqf_reference_poly_reduce)
#define poly_caddq DILITHIUM_NAMESPACE(pqf_reference_poly_caddq)
#define poly_add DILITHIUM_NAMESPACE(pqf_reference_poly_add)
#define poly_sub DILITHIUM_NAMESPACE(pqf_reference_poly_sub)
#define poly_shiftl DILITHIUM_NAMESPACE(pqf_reference_poly_shiftl)
#define poly_pointwise_montgomery DILITHIUM_NAMESPACE(pqf_reference_poly_pointwise)
/* Retain packing, rejection sampling, hints and norm checks verbatim. */
#include "../../../../ngcc/kex-04/Implementations/Reference_Implementation/DKEX-128/dilithium/poly.c"
#undef poly_reduce
#undef poly_caddq
#undef poly_add
#undef poly_sub
#undef poly_shiftl
#undef poly_pointwise_montgomery

void pqf_mldsa_reduce(int32_t *);
void pqf_mldsa_caddq(int32_t *);
void pqf_mldsa_add(int32_t *, const int32_t *, const int32_t *);
void pqf_mldsa_sub(int32_t *, const int32_t *, const int32_t *);
void pqf_mldsa_shiftl(int32_t *);
void pqf_mldsa_pointwise(int32_t *, const int32_t *, const int32_t *);
void DILITHIUM_NAMESPACE(poly_reduce)(poly *a) {
    pqf_mldsa_reduce(a->coeffs);
}
void DILITHIUM_NAMESPACE(poly_caddq)(poly *a) {
    pqf_mldsa_caddq(a->coeffs);
}
void DILITHIUM_NAMESPACE(poly_add)(poly *c, const poly *a, const poly *b) {
    pqf_mldsa_add(c->coeffs, a->coeffs, b->coeffs);
}
void DILITHIUM_NAMESPACE(poly_sub)(poly *c, const poly *a, const poly *b) {
    pqf_mldsa_sub(c->coeffs, a->coeffs, b->coeffs);
}
void DILITHIUM_NAMESPACE(poly_shiftl)(poly *a) {
    pqf_mldsa_shiftl(a->coeffs);
}
void DILITHIUM_NAMESPACE(poly_pointwise_montgomery)(poly *c, const poly *a, const poly *b) {
    pqf_mldsa_pointwise(c->coeffs, a->coeffs, b->coeffs);
}
