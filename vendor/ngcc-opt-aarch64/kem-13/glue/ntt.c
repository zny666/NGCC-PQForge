#include "parameters.h"
/* Retain the original zeta tables and scalar pair helper. */
#define DKE_ntt pqf_reference_ntt
#define DKE_invntt pqf_reference_invntt
#if DKE_MODE == 128
#include "../../../ngcc/kem-13/Implementations/Reference_Implementation/DKEM-128/ntt.c"
#elif DKE_MODE == 256
#include "../../../ngcc/kem-13/Implementations/Reference_Implementation/DKEM-256/ntt.c"
#else
#include "../../../ngcc/kem-13/Implementations/Reference_Implementation/DKEM-512/ntt.c"
#endif
#undef DKE_ntt
#undef DKE_invntt

void pqf_ntt(int16_t *, const int16_t *, unsigned, int, int);
void pqf_dkem512_ntt(int16_t *, const int16_t *, unsigned, int, int);
void pqf_invntt(int16_t *, const int16_t *, unsigned, int, int, int);
void DKE_ntt(int16_t *r) {
#if DKE_MODE == 512
    pqf_dkem512_ntt(r, DKE_zetas, DKE_N, DKE_Q, DKE_QINV);
#else
    pqf_ntt(r, DKE_zetas, DKE_N, DKE_Q, DKE_QINV);
#endif
}
void DKE_invntt(int16_t *r) {
    pqf_invntt(r, DKE_zetas, DKE_N, DKE_Q, DKE_QINV, DKE_INVNTT_F);
}
