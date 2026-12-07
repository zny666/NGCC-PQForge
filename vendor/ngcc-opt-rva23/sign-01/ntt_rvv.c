/* RVV NTT overlay for Aigis-Sig+: reference translation unit retained
 * (renamed) as differential oracle and zeta/mont_invn table source. */
#define ntt pqf_sign01_oracle_ntt
#define invntt_frominvmont pqf_sign01_oracle_invntt
#include "ntt.c"
#undef ntt
#undef invntt_frominvmont

void pqf_rvv_ntt512(int32_t *p, const int32_t *zetas);
void pqf_rvv_invntt512(int32_t *p, const int32_t *zetas, int32_t mont_invn);

void ntt(int32_t p[PARAM_N]) { pqf_rvv_ntt512(p, zetas); }
void invntt_frominvmont(int32_t p[PARAM_N]) {
    pqf_rvv_invntt512(p, zetas, (int32_t)mont_invn);
}
