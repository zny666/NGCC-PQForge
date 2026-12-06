/* DKEM/ADKEX Ding NTT overlay: reference ntt.c included under renamed NTT
 * symbols for its DKE_zetas table; DKE_ntt/DKE_invntt call RVV SEW16 kernels
 * (asm/ntt.S, Montgomery borrow trick + Barrett invNTT). DKE_basemul and the
 * reduce helpers stay reference. Dispatch by DKE_N/DKE_Q (DKE_MODE). */
#define DKE_ntt pqf_ref_DKE_ntt
#define DKE_invntt pqf_ref_DKE_invntt
#include "ntt.c"
#undef DKE_ntt
#undef DKE_invntt

extern void pqf_dke_ntt_256_3329(int16_t *r, const int16_t *zetas);
extern void pqf_dke_invntt_256_3329(int16_t *r, const int16_t *zetas);
extern void pqf_dke_ntt_512_7681_br(int16_t *r, const int16_t *zetas);
extern void pqf_dke_invntt_512_7681(int16_t *r, const int16_t *zetas);

void DKE_ntt(int16_t r[DKE_N])
{
#if DKE_N == 256 && DKE_Q == 3329
    pqf_dke_ntt_256_3329(r, DKE_zetas);
#elif DKE_N == 512 && DKE_Q == 7681
    pqf_dke_ntt_512_7681_br(r, DKE_zetas);
#else
#error "unsupported DKE NTT parameters"
#endif
}

void DKE_invntt(int16_t r[DKE_N])
{
#if DKE_N == 256 && DKE_Q == 3329
    pqf_dke_invntt_256_3329(r, DKE_zetas);
#elif DKE_N == 512 && DKE_Q == 7681
    pqf_dke_invntt_512_7681(r, DKE_zetas);
#else
#error "unsupported DKE NTT parameters"
#endif
}
