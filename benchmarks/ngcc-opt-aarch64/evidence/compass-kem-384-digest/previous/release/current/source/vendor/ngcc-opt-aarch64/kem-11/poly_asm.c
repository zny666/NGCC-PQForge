#include "poly.h"
#include "ntt.h"
#include "reduce.h"
#undef poly_basemul_montgomery
#define poly_basemul_montgomery pqf_compass_reference_poly_basemul
#undef poly_reduce
#undef poly_tomont
#define poly_reduce pqf_compass_reference_poly_reduce
#define poly_tomont pqf_compass_reference_poly_tomont
#undef poly_ntt
#define poly_ntt pqf_compass_reference_poly_ntt
void pqf_compass_reference_poly_reduce(poly *);
#include "../../ngcc/kem-11/Implementations and Test_Vectors/Implementations/Reference_Implementation/COMPASS-KEM-128/poly.c"
#undef poly_basemul_montgomery
#define poly_basemul_montgomery COMPASS_KEM_NAMESPACE(poly_basemul_montgomery)
#undef poly_reduce
#undef poly_tomont
#define poly_reduce COMPASS_KEM_NAMESPACE(poly_reduce)
#define poly_tomont COMPASS_KEM_NAMESPACE(poly_tomont)
#undef poly_ntt
#define poly_ntt COMPASS_KEM_NAMESPACE(poly_ntt)

extern void pqf_compass_basemul16(int16_t *, const int16_t *, const int16_t *,
                               const int16_t *, unsigned, int, int);
void poly_basemul_montgomery(poly *r, const poly *a, const poly *b)
{
    pqf_compass_basemul16(r->coeffs, a->coeffs, b->coeffs,
                       zetas + COMPASS_KEM_N / 4, COMPASS_KEM_N,
                       COMPASS_KEM_Q, QINV);
}

extern void pqf_compass_poly16(int16_t *, unsigned, int, int, int, int, unsigned);
void poly_reduce(poly *r)
{
    pqf_compass_poly16(r->coeffs, COMPASS_KEM_N, COMPASS_KEM_Q, QINV,
                    ((1 << 26) + COMPASS_KEM_Q / 2) / COMPASS_KEM_Q, 0, 0);
}
void poly_tomont(poly *r)
{
    pqf_compass_poly16(r->coeffs, COMPASS_KEM_N, COMPASS_KEM_Q, QINV, 0,
                    (1ULL << 32) % COMPASS_KEM_Q, 1);
}
void poly_ntt(poly *r)
{
    ntt(r->coeffs);
    poly_reduce(r);
}
