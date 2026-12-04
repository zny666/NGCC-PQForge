void pqf_ops_stage(int32_t *, const int32_t *, unsigned long, unsigned long,
                   uint32_t, uint32_t, unsigned);
void pqf_ops_scale(int32_t *, unsigned long, int32_t, uint32_t, uint32_t);

void ntt(int32_t a[N])
{
    unsigned k = 1;
    for (unsigned len = N / 2; len; len >>= 1) {
        pqf_ops_stage(a, zetas + k, N, len, Q, 0xfd001001u, 0);
        k += N / (2 * len);
    }
}

void invntt_tomont(int32_t a[N])
{
    unsigned k = N - 1;
    for (unsigned len = 1; len < N; len <<= 1) {
        pqf_ops_stage(a, zetas + k, N, len, Q, 0xfd001001u, 1);
        k -= N / (2 * len);
    }
    pqf_ops_scale(a, N, f, Q, 0xfd001001u);
}

#ifdef PQF_OPS_TEST_HOOKS
const int32_t *pqf_ops_test_zetas(void) { return zetas; }
int32_t pqf_ops_test_factor(void) { return f; }
#endif
