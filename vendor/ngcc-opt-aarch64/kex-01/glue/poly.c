#include "parameters.h"
#include "poly.h"
#define DKE_poly_reduce pqf_reference_poly_reduce
#define DKE_poly_reduce_center pqf_reference_poly_reduce_center
#define DKE_poly_add pqf_reference_poly_add
#define DKE_poly_sub pqf_reference_poly_sub
#define DKE_poly_tomont pqf_reference_poly_tomont
#define DKE_poly_basemul_montgomery pqf_reference_poly_basemul
#define DKE_poly_ntt pqf_reference_poly_ntt
#define DKE_poly_invntt_tomont pqf_reference_poly_invntt
#define DKE_poly_scale2 pqf_reference_poly_scale2
#if DKE_MODE == 128
#include "../../../ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-128/poly.c"
#elif DKE_MODE == 256
#include "../../../ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-256/poly.c"
#else
#include "../../../ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-512/poly.c"
#endif
#undef DKE_poly_reduce
#undef DKE_poly_reduce_center
#undef DKE_poly_add
#undef DKE_poly_sub
#undef DKE_poly_tomont
#undef DKE_poly_basemul_montgomery
#undef DKE_poly_ntt
#undef DKE_poly_invntt_tomont
#undef DKE_poly_scale2

void pqf_reduce(int16_t *, unsigned, int, int);
void pqf_add(int16_t *, const int16_t *, const int16_t *, unsigned);
void pqf_sub(int16_t *, const int16_t *, const int16_t *, unsigned);
void pqf_tomont(int16_t *, unsigned, int, int, int);
void pqf_basemul(int16_t *, const int16_t *, const int16_t *,
                 const int16_t *, unsigned, int, int);
void DKE_poly_reduce(poly *r) {
    pqf_reduce(r->coeffs, DKE_N, DKE_Q, ((1 << 26) + DKE_Q / 2) / DKE_Q);
}
void DKE_poly_reduce_center(poly *r) { DKE_poly_reduce(r); }
void DKE_poly_ntt(poly *r) { DKE_ntt(r->coeffs); DKE_poly_reduce(r); }
void DKE_poly_invntt_tomont(poly *r) { DKE_invntt(r->coeffs); }
void DKE_poly_scale2(poly *r) { DKE_poly_add(r, r, r); }
void DKE_poly_add(poly *r, const poly *a, const poly *b) {
    pqf_add(r->coeffs, a->coeffs, b->coeffs, DKE_N);
}
void DKE_poly_sub(poly *r, const poly *a, const poly *b) {
    pqf_sub(r->coeffs, a->coeffs, b->coeffs, DKE_N);
}
void DKE_poly_tomont(poly *r) {
    pqf_tomont(r->coeffs, DKE_N, DKE_Q, DKE_QINV, (1ULL << 32) % DKE_Q);
}
void DKE_poly_basemul_montgomery(poly *r, const poly *a, const poly *b) {
    pqf_basemul(r->coeffs, a->coeffs, b->coeffs,
                 DKE_zetas + DKE_NTT_ZETAS_LEN / 2, DKE_N, DKE_Q, DKE_QINV);
}
