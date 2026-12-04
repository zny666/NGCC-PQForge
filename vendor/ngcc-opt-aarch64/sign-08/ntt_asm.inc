#include <stdint.h>

/* The tables, fqinv, basemul and baseinv remain the native implementation. */
#undef ntt
#undef invntt_tomont
#define ntt pqf_darts_reference_ntt
#define invntt_tomont pqf_darts_reference_invntt
#include "reference/ntt.inc"
#undef ntt
#undef invntt_tomont
#define ntt DARTS_NAMESPACE(ntt)
#define invntt_tomont DARTS_NAMESPACE(invntt_tomont)

void pqf_darts_stage(int32_t *, const int32_t *, unsigned long,
                     unsigned long, uint32_t, uint32_t, unsigned);
void pqf_darts_scale(int32_t *, unsigned long, int32_t, uint32_t, uint32_t);

void ntt(int32_t a[N])
{
    unsigned k = 1;
    for (unsigned len = N / 2; len >= 4; len >>= 1) {
        pqf_darts_stage(a, zetas + k, N, len, Q, QINV, 0);
        k += N / (2 * len);
    }
}

void invntt_tomont(int32_t a[N])
{
    unsigned k = 0;
    for (unsigned len = 4; len <= N / 2; len <<= 1) {
        pqf_darts_stage(a, zetas_inv + k, N, len, Q, QINV, 1);
        k += N / (2 * len);
    }
    pqf_darts_scale(a, N, zetas_inv[N / 4 - 1], Q, QINV);
}
