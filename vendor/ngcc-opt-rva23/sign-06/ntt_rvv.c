/* RVV NTT overlay for COMPASS-SIG (q=2081281, N=256): reference translation
 * unit retained (renamed) as oracle and zeta table source. */
#define ntt pqf_sign06_oracle_ntt
#define invntt_tomont pqf_sign06_oracle_invntt
#include "ntt.c"
#undef ntt
#undef invntt_tomont

void pqf_rvv_ntt256c(int32_t *p, const int32_t *zetas);
void pqf_rvv_invntt256c(int32_t *p, const int32_t *zetas, int32_t f);

void ntt(int32_t a[N]) { pqf_rvv_ntt256c(a, zetas); }
void invntt_tomont(int32_t a[N]) {
#if (Q == 8380417)
    pqf_rvv_invntt256c(a, zetas, 20989);
#elif (Q == 2081281)
    pqf_rvv_invntt256c(a, zetas, 537178);
#else
#error "unsupported Q"
#endif
}
