#include "target.h"
#include "ntt.h"
#include "reduce.h"

#define ntt pqf_aigis_reference_ntt
#define invntt_frominvmont pqf_aigis_reference_invntt
#include "reference/ntt.inc"
#undef ntt
#undef invntt_frominvmont

void pqf_aigis_stage(int32_t *, const int32_t *, unsigned long,
                     unsigned long, uint32_t, uint32_t, unsigned);
void pqf_aigis_scale(int32_t *, unsigned long, int32_t, uint32_t, uint32_t);

void ntt(int32_t a[PARAM_N])
{
    unsigned k = 1;
    for (unsigned len = PARAM_N / 2; len; len >>= 1) {
        pqf_aigis_stage(a, zetas + k, PARAM_N, len, PARAM_Q, QINV, 0);
        k += PARAM_N / (2 * len);
    }
}

void invntt_frominvmont(int32_t a[PARAM_N])
{
    unsigned k = PARAM_N - 1;
    for (unsigned len = 1; len < PARAM_N; len <<= 1) {
        pqf_aigis_stage(a, zetas + k, PARAM_N, len, PARAM_Q, QINV, 1);
        k -= PARAM_N / (2 * len);
    }
    pqf_aigis_scale(a, PARAM_N, 39644, PARAM_Q, QINV);
}

/* Stage oracle uses the actual literal table, including inverse ordering. */
void pqf_aigis_reference_stage(int32_t a[PARAM_N], unsigned len,
                               unsigned k, unsigned inverse)
{
    for (unsigned start = 0; start < PARAM_N; start += 2 * len) {
        int32_t zeta = inverse ? -zetas[k--] : zetas[k++];
        for (unsigned j = start; j < start + len; ++j) {
            int32_t u = a[j], v = a[j + len];
            if (inverse) {
                a[j] = u + v;
                a[j + len] = montgomery_reduce((int64_t)zeta * (u - v));
            } else {
                int32_t t = montgomery_reduce((int64_t)zeta * v);
                a[j] = u + t;
                a[j + len] = u - t;
            }
        }
    }
}

void pqf_aigis_assembly_stage(int32_t a[PARAM_N], unsigned len,
                              unsigned k, unsigned inverse)
{
    pqf_aigis_stage(a, zetas + k, PARAM_N, len, PARAM_Q, QINV, inverse);
}
