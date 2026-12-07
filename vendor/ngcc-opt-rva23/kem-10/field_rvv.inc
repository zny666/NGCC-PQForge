/* BRA field products via RVV zvbc carry-less multiply (shared pqf_clmul_acc).
 * The reference bit-serial shift-and-XOR ur_mul/ur_sqr are the hotspots;
 * reduce, inverse schedule, nth_root, samplers and serialization stay exactly
 * as the reference (included under renamed product symbols). */
extern void pqf_clmul_acc(uint64_t *r, uint64_t a, uint64_t b);

void rbc_elt_ur_mul(rbc_elt_ur o, const rbc_elt a, const rbc_elt b) {
  uint64_t tmp[2 * PQF_BRA_SIZE];
  memset(tmp, 0, sizeof(tmp));
  for (unsigned i = 0; i < PQF_BRA_SIZE; ++i)
    for (unsigned j = 0; j < PQF_BRA_SIZE; ++j)
      pqf_clmul_acc(tmp + i + j, a[i], b[j]);
  memcpy(o, tmp, PQF_BRA_UR_WORDS * 8);
}

void rbc_elt_ur_sqr(rbc_elt_ur o, const rbc_elt a) {
  uint64_t tmp[2 * PQF_BRA_SIZE];
  memset(tmp, 0, sizeof(tmp));
  for (unsigned i = 0; i < PQF_BRA_SIZE; ++i)
    pqf_clmul_acc(tmp + 2 * i, a[i], a[i]);
  memcpy(o, tmp, PQF_BRA_UR_WORDS * 8);
}

void rbc_elt_mul(rbc_elt o, const rbc_elt a, const rbc_elt b) {
  rbc_elt_ur t;
  rbc_elt_ur_mul(t, a, b);
  rbc_elt_reduce(o, t);
}

void rbc_elt_sqr(rbc_elt o, const rbc_elt a) {
  rbc_elt_ur t;
  rbc_elt_ur_sqr(t, a);
  rbc_elt_reduce(o, t);
}

/* Exact reference inverse schedule (o == e alias safe), now on fast products. */
void rbc_elt_inv(rbc_elt o, const rbc_elt e) {
  rbc_elt tmp;
  rbc_elt_set(tmp, e);
  for (int i = 0; i < PQF_BRA_M - 2; ++i) {
    rbc_elt_sqr(o, tmp);
    rbc_elt_mul(tmp, o, e);
  }
  rbc_elt_sqr(o, tmp);
}

void rbc_elt_nth_root(rbc_elt o, const rbc_elt e, uint32_t n) {
  uint32_t exp = n * (PQF_BRA_M - 1) % PQF_BRA_M;
  if (exp == 0) { rbc_elt_set(o, e); return; }
  rbc_elt_sqr(o, e);
  for (size_t i = 0; i < exp - 1; ++i) rbc_elt_sqr(o, o);
}
