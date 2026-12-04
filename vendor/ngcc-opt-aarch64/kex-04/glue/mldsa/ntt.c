#include "ntt.h"
#undef ntt
#undef invntt_tomont
#define ntt DILITHIUM_NAMESPACE(pqf_reference_ntt)
#define invntt_tomont DILITHIUM_NAMESPACE(pqf_reference_invntt)
/* The three parameter directories use the same 256-entry twiddle table. */
#include "../../../../ngcc/kex-04/Implementations/Reference_Implementation/DKEX-128/dilithium/ntt.c"
#undef ntt
#undef invntt_tomont

void pqf_mldsa_ntt(int32_t *, const int32_t *);
void pqf_mldsa_invntt(int32_t *, const int32_t *);
void DILITHIUM_NAMESPACE(ntt)(int32_t a[N]) {
    pqf_mldsa_ntt(a, zetas);
}
void DILITHIUM_NAMESPACE(invntt_tomont)(int32_t a[N]) {
    pqf_mldsa_invntt(a, zetas);
}
