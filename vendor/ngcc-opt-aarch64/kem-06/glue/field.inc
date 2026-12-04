/* Preserve the submitted ABI, samplers, serialization and inverse schedule.
 * Only the four product/square entry points use the local PMULL assembly.
 */
extern void PQF_BRA_MUL(uint64_t *, const uint64_t *, const uint64_t *);
extern void PQF_BRA_SQR(uint64_t *, const uint64_t *);
extern void PQF_BRA_UR_MUL(uint64_t *, const uint64_t *, const uint64_t *);
extern void PQF_BRA_UR_SQR(uint64_t *, const uint64_t *);

_Static_assert(sizeof(rbc_elt) == 16, "BRA field element ABI");
_Static_assert(sizeof(rbc_elt_ur) == PQF_BRA_UR_WORDS * 8, "BRA raw product ABI");

void rbc_elt_mul(rbc_elt o, const rbc_elt a, const rbc_elt b) {
  PQF_BRA_MUL(o, a, b);
}

void rbc_elt_sqr(rbc_elt o, const rbc_elt a) {
  PQF_BRA_SQR(o, a);
}

void rbc_elt_ur_mul(rbc_elt_ur o, const rbc_elt a, const rbc_elt b) {
  PQF_BRA_UR_MUL(o, a, b);
}

void rbc_elt_ur_sqr(rbc_elt_ur o, const rbc_elt a) {
  PQF_BRA_UR_SQR(o, a);
}

/* Keep the exact reference alias behavior, including o == e. */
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
  if (exp == 0) {
    rbc_elt_set(o, e);
    return;
  }
  rbc_elt_sqr(o, e);
  for (size_t i = 0; i < exp - 1; ++i) {
    rbc_elt_sqr(o, o);
  }
}
