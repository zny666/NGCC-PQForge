/* RVV NTT overlay for Aigis-Enc+: the reference translation unit is retained
 * (renamed) as a differential oracle and zeta table source; ntt/invntt call
 * the generated RVV kernels (asm/ntt.S, SEW=16, exact reference reduction
 * semantics). q=3329, NTT_DIM=128 contract identical to the reference. */
#define ntt pqf_aigis_oracle_ntt
#define invntt pqf_aigis_oracle_invntt
#include "ntt.c"
#undef ntt
#undef invntt

void pqf_aigis_rvv_fwd128(int16_t *a, const int16_t *zetas);
void pqf_aigis_rvv_inv128(int16_t *a, const int16_t *zetas_inv);

#if PARAM_Q != 3329 || NTT_DIM != 128
#error "RVV NTT kernels require q=3329 and NTT_DIM=128"
#endif

void ntt(int16_t *a) { pqf_aigis_rvv_fwd128(a, zetas); }
void invntt(int16_t *a) { pqf_aigis_rvv_inv128(a, zetas_inv); }
