#include "poly.h"
#include "reduce.h"
#undef poly_reduce
#undef poly_add
#undef poly_sub
#undef poly_tomont
#undef poly_basemul_montgomery
#define poly_reduce pqf_rudra_reference_poly_reduce
#define poly_add pqf_rudra_reference_poly_add
#define poly_sub pqf_rudra_reference_poly_sub
#define poly_tomont pqf_rudra_reference_poly_tomont
#define poly_basemul_montgomery pqf_rudra_reference_poly_basemul
#if KEM_N == 64
#include "../../ngcc/kem-34/Implementations/Reference_Implementation/lwekem128/poly.c"
#elif KEM_N == 128
#include "../../ngcc/kem-34/Implementations/Reference_Implementation/lwekem256/poly.c"
#else
#include "../../ngcc/kem-34/Implementations/Reference_Implementation/lwekem512/poly.c"
#endif
#undef poly_reduce
#undef poly_add
#undef poly_sub
#undef poly_tomont
#undef poly_basemul_montgomery
#define poly_reduce KEM_NAMESPACE(poly_reduce)
#define poly_add KEM_NAMESPACE(poly_add)
#define poly_sub KEM_NAMESPACE(poly_sub)
#define poly_tomont KEM_NAMESPACE(poly_tomont)
#define poly_basemul_montgomery KEM_NAMESPACE(poly_basemul_montgomery)

extern void pqf_rudra_poly(uint16_t *, const uint16_t *, const uint16_t *,
                           unsigned, unsigned, unsigned, unsigned, unsigned);
void poly_reduce(poly *r)
{
    pqf_rudra_poly(r->coeffs, r->coeffs, 0, KEM_N, KEM_Q, QINV, MONT_2, 0);
}
void poly_add(poly *r, const poly *a, const poly *b)
{
    pqf_rudra_poly(r->coeffs, a->coeffs, b->coeffs, KEM_N, KEM_Q, QINV, MONT_2, 1);
}
void poly_sub(poly *r, const poly *a, const poly *b)
{
    pqf_rudra_poly(r->coeffs, a->coeffs, b->coeffs, KEM_N, KEM_Q, QINV, MONT_2, 2);
}
void poly_tomont(poly *r)
{
    pqf_rudra_poly(r->coeffs, r->coeffs, 0, KEM_N, KEM_Q, QINV, MONT_2, 3);
}
void poly_basemul_montgomery(poly *r, const poly *a, const poly *b)
{
    pqf_rudra_poly(r->coeffs, a->coeffs, b->coeffs, KEM_N, KEM_Q, QINV, MONT_2, 4);
}
