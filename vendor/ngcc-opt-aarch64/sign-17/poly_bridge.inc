void pqf_ops_pointwise(int32_t *, const int32_t *, const int32_t *,
                       unsigned long, uint32_t, uint32_t);
void pqf_ops_reduce(int32_t *, unsigned long, uint32_t);
void pqf_ops_caddq(int32_t *, unsigned long, uint32_t);
void pqf_ops_add(int32_t *, const int32_t *, const int32_t *, unsigned long);
void pqf_ops_sub(int32_t *, const int32_t *, const int32_t *, unsigned long);
void pqf_ops_shiftl(int32_t *, unsigned long);

void poly_pointwise_montgomery(poly *c, const poly *a, const poly *b)
{
    pqf_ops_pointwise(c->coeffs, a->coeffs, b->coeffs, N, Q, 0xfd001001u);
}
void poly_reduce(poly *a) { pqf_ops_reduce(a->coeffs, N, Q); }
void poly_caddq(poly *a) { pqf_ops_caddq(a->coeffs, N, Q); }
void poly_add(poly *c, const poly *a, const poly *b)
{
    pqf_ops_add(c->coeffs, a->coeffs, b->coeffs, N);
}
void poly_sub(poly *c, const poly *a, const poly *b)
{
    pqf_ops_sub(c->coeffs, a->coeffs, b->coeffs, N);
}
void poly_shiftl(poly *a) { pqf_ops_shiftl(a->coeffs, N); }

#ifdef PQF_OPS_TEST_HOOKS
unsigned pqf_ops_test_rej_uniform(int32_t *a, unsigned len,
                                 const uint8_t *buf, unsigned bytes)
{
    return rej_uniform(a, len, buf, bytes);
}
unsigned pqf_ops_test_rej_eta(int32_t *a, unsigned len,
                             const uint8_t *buf, unsigned bytes)
{
    return rej_eta(a, len, buf, bytes);
}
#endif
