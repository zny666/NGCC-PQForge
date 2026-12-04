#include "params.h"
#include "ntt.h"
#include "reduce.h"

/* Keep the submission's parameter-dependent twiddle tables unchanged. */
#undef ntt
#undef invntt
#define ntt pqf_compass_reference_ntt
#define invntt pqf_compass_reference_invntt
#include "../../ngcc/kem-11/Implementations and Test_Vectors/Implementations/Reference_Implementation/COMPASS-KEM-128/ntt.c"
#undef ntt
#undef invntt
#define ntt COMPASS_KEM_NAMESPACE(ntt)
#define invntt COMPASS_KEM_NAMESPACE(invntt)

extern void pqf_compass_ntt16(int16_t *, const int16_t *, unsigned, int,
                            int, int, unsigned, int);

void ntt(int16_t *r)
{
    pqf_compass_ntt16(r, zetas, COMPASS_KEM_N, COMPASS_KEM_Q, QINV,
                   ((1 << 26) + COMPASS_KEM_Q / 2) / COMPASS_KEM_Q, 0, 0);
}

void invntt(int16_t *r)
{
    pqf_compass_ntt16(r, zetas, COMPASS_KEM_N, COMPASS_KEM_Q, QINV,
                   ((1 << 26) + COMPASS_KEM_Q / 2) / COMPASS_KEM_Q, 1,
                   COMPASS_KEM_Q == 3329 ? 1441 : 1912);
}
