#include "params.h"
#include "poly.h"
#include <stddef.h>
#if PARAM_Q != 3329 || NTT_DIM != 128 || PARAM_K != 1
#error "Only registered Aigis-Enc+ parameter contracts are supported"
#endif
#define poly_mont_mul pqf_aigis_oracle_poly_mont_mul
#define poly_add pqf_aigis_oracle_poly_add
#define poly_sub pqf_aigis_oracle_poly_sub
#define poly_getmontgomery pqf_aigis_oracle_poly_getmontgomery
#if PARAMS == 1
#include "retained/1_poly.c"
#elif PARAMS == 2
#include "retained/2_poly.c"
#elif PARAMS == 3
#include "retained/3_poly.c"
#else
#error "Unsupported Aigis-Enc+ parameter"
#endif
#undef poly_mont_mul
#undef poly_add
#undef poly_sub
#undef poly_getmontgomery
void pqf_aigis_oracle_helper4(int16_t *r, const int16_t *a, const int16_t *b)
{
    mont_mul4(r, a, b);
}
void pqf_aigis_oracle_helper8(int16_t *r, const int16_t *a, const int16_t *b)
{
    mont_mul8(r, a, b);
}
void pqf_aigis_mul4(int16_t *, const int16_t *, const int16_t *, const int16_t *);
void pqf_aigis_mul8(int16_t *, const int16_t *, const int16_t *, const int16_t *);
void pqf_aigis_mul16(int16_t *, const int16_t *, const int16_t *, const int16_t *);
void pqf_aigis_add(int16_t *, const int16_t *, const int16_t *, size_t);
void pqf_aigis_sub(int16_t *, const int16_t *, const int16_t *, size_t);
void pqf_aigis_tomont(int16_t *, size_t);
void poly_add(poly *r, const poly *a, const poly *b)
{
    pqf_aigis_add(r->coeffs, a->coeffs, b->coeffs, PARAM_N);
}
void poly_sub(poly *r, const poly *a, const poly *b)
{
    pqf_aigis_sub(r->coeffs, a->coeffs, b->coeffs, PARAM_N);
}
void poly_getmontgomery(poly *r)
{
    pqf_aigis_tomont(r->coeffs, PARAM_N);
}
void poly_mont_mul(poly *r, const poly *a, const poly *b)
{
#if PARAMS == 1
    pqf_aigis_mul4(r->coeffs, a->coeffs, b->coeffs, NTT_Y);
#elif PARAMS == 2
    pqf_aigis_mul8(r->coeffs, a->coeffs, b->coeffs, NTT_Y);
#else
    pqf_aigis_mul16(r->coeffs, a->coeffs, b->coeffs, NTT_Y);
#endif
}
