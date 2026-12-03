#include "polyvec.h"
#include "reduce.h"
#undef polyvec_basemul_acc_montgomery
#define polyvec_basemul_acc_montgomery pqf_rudra_reference_dot
#if KEM_N == 64
#include "../../ngcc/kem-34/Implementations/Reference_Implementation/lwekem128/polyvec.c"
#elif KEM_N == 128
#include "../../ngcc/kem-34/Implementations/Reference_Implementation/lwekem256/polyvec.c"
#else
#include "../../ngcc/kem-34/Implementations/Reference_Implementation/lwekem512/polyvec.c"
#endif
#undef polyvec_basemul_acc_montgomery
#define polyvec_basemul_acc_montgomery KEM_NAMESPACE(polyvec_basemul_acc_montgomery)

extern void pqf_rudra_dot(uint16_t *, const uint16_t *, const uint16_t *,
                          unsigned, unsigned, unsigned, unsigned, unsigned);
void polyvec_basemul_acc_montgomery(poly *r, const polyvec *a, const polyvec *b)
{
    pqf_rudra_dot(r->coeffs, a->vec[0].coeffs, b->vec[0].coeffs,
                 KEM_N, KEM_L, KEM_Q, QINV, MONT_2);
}
