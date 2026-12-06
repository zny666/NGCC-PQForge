#include <stdint.h>
#include "params.h"
#include "ntt.h"
#include "reduce.h"

/* Retain the delivered tables and scalar transforms as differential oracles. */
#undef ntt
#undef invntt_tomont
#define ntt pqf_compass_reference_ntt
#define invntt_tomont pqf_compass_reference_invntt
#include "ntt_reference.inc"
#undef ntt
#undef invntt_tomont
#define ntt COMPASS_SIG_NAMESPACE(ntt)
#define invntt_tomont COMPASS_SIG_NAMESPACE(invntt_tomont)

void pqf_compass_stage(int32_t *, const int32_t *, unsigned long,
                       unsigned long, uint32_t, uint32_t, unsigned);
void pqf_compass_scale(int32_t *, unsigned long, int32_t, uint32_t, uint32_t);

void ntt(int32_t a[N])
{
    unsigned k = 1;
    for (unsigned len = N / 2; len; len >>= 1) {
        pqf_compass_stage(a, zetas + k, N, len, Q, QINV, 0);
        k += N / (2 * len);
    }
}

void invntt_tomont(int32_t a[N])
{
    unsigned k = N - 1;
    for (unsigned len = 1; len < N; len <<= 1) {
        pqf_compass_stage(a, zetas + k, N, len, Q, QINV, 1);
        k -= N / (2 * len);
    }
    /* The baseline uses /256 even for N=512. Preserve its KAT semantics. */
    pqf_compass_scale(a, N, Q == 8380417 ? 20989 : 537178, Q, QINV);
}
