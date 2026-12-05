#define mq_poly_ntt pqf_reference_ntt
#define mq_poly_intt pqf_reference_intt
#include "../../../ngcc/kem-30/Implementations/Reference_Implementation/x86/POLARLAC-Light/ntt.c"
#undef mq_poly_ntt
#undef mq_poly_intt

extern void pqf_butterfly(int16_t *, int16_t *, unsigned, int16_t, unsigned);

void mq_poly_ntt(int16_t *a)
{
    unsigned k = 1;
    for (unsigned len = RL_KEM_N / 2; len >= 2; len >>= 1)
        for (unsigned start = 0; start < RL_KEM_N; start += 2 * len)
            pqf_butterfly(a + start, a + start + len, len, f[k++], 0);
}

void mq_poly_intt(int16_t *a)
{
    unsigned k = 0;
    for (unsigned len = 2; len <= RL_KEM_N / 2; len <<= 1)
        for (unsigned start = 0; start < RL_KEM_N; start += 2 * len)
            pqf_butterfly(a + start, a + start + len, len, fn[k++], 1);
    for (unsigned j = 0; j < RL_KEM_N; ++j)
        a[j] = fqmul(a[j], fn[127]);
}
