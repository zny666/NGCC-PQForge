/* PMULL products in the reference little-endian polynomial limb layout. */
#include <arm_neon.h>

static inline void pqf_clmul_acc(uint64_t *r, uint64_t a, uint64_t b) {
  uint64x2_t p = vreinterpretq_u64_p128(vmull_p64((poly64_t)a, (poly64_t)b));
  r[0] ^= vgetq_lane_u64(p, 0);
  r[1] ^= vgetq_lane_u64(p, 1);
}

static inline void pqf_mul_raw(uint64_t *r, const uint64_t *a, const uint64_t *b) {
  memset(r, 0, sizeof(uint64_t) * RBC_ELT_UR_SIZE);
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i)
    for (unsigned j = 0; j < RBC_ELT_SIZE; ++j)
      pqf_clmul_acc(r + i + j, a[i], b[j]);
}

static inline void pqf_sqr_raw(uint64_t *r, const uint64_t *a) {
  memset(r, 0, sizeof(uint64_t) * RBC_ELT_UR_SIZE);
  /* Cross terms cancel in characteristic two. */
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i)
    pqf_clmul_acc(r + 2 * i, a[i], a[i]);
}

/* Reference sparse-modulus folds; copy input to support in-place reduction. */
static inline void pqf_reduce(rbc_elt o, const uint64_t *e) {
#if RBC_FIELD_M == 127
  uint64_t lo = e[0], hi = e[1];
  uint64_t tmp = (e[2] >> 62) ^ (e[3] << 2);
  hi ^= tmp ^ (tmp >> 1);
  tmp = (hi >> 63) ^ (e[2] << 1);
  o[0] = lo ^ tmp ^ (tmp << 1);
  o[1] = hi & UINT64_C(0x7fffffffffffffff);
#elif RBC_FIELD_M == 163
  rbc_elt_ur t;
  memcpy(t, e, sizeof(t));
  t[3] ^= (t[5] >> 28) ^ (t[5] >> 29) ^ (t[5] >> 32) ^ (t[5] >> 35);
  t[2] ^= (t[5] << 36) ^ (t[5] << 35) ^ (t[5] << 32) ^ (t[5] << 29)
        ^ (t[4] >> 28) ^ (t[4] >> 29) ^ (t[4] >> 32) ^ (t[4] >> 35);
  t[1] ^= (t[4] << 36) ^ (t[4] << 35) ^ (t[4] << 32) ^ (t[4] << 29)
        ^ (t[3] >> 28) ^ (t[3] >> 29) ^ (t[3] >> 32) ^ (t[3] >> 35);
  t[0] ^= (t[3] << 36) ^ (t[3] << 35) ^ (t[3] << 32) ^ (t[3] << 29);
  uint64_t tmp = t[2] >> 35;
  o[0] = t[0] ^ (tmp << 7) ^ (tmp << 6) ^ (tmp << 3) ^ tmp;
  o[1] = t[1];
  o[2] = t[2] & UINT64_C(0x7ffffffff);
#elif RBC_FIELD_M == 229
  rbc_elt_ur t;
  memcpy(t, e, sizeof(t));
  t[4] ^= (t[7] >> 27) ^ (t[7] >> 33) ^ (t[7] >> 36) ^ (t[7] >> 37);
  t[3] ^= (t[7] << 37) ^ (t[7] << 31) ^ (t[7] << 28) ^ (t[7] << 27)
        ^ (t[6] >> 27) ^ (t[6] >> 33) ^ (t[6] >> 36) ^ (t[6] >> 37);
  t[2] ^= (t[6] << 37) ^ (t[6] << 31) ^ (t[6] << 28) ^ (t[6] << 27)
        ^ (t[5] >> 27) ^ (t[5] >> 33) ^ (t[5] >> 36) ^ (t[5] >> 37);
  t[1] ^= (t[5] << 37) ^ (t[5] << 31) ^ (t[5] << 28) ^ (t[5] << 27)
        ^ (t[4] >> 27) ^ (t[4] >> 33) ^ (t[4] >> 36) ^ (t[4] >> 37);
  t[0] ^= (t[4] << 37) ^ (t[4] << 31) ^ (t[4] << 28) ^ (t[4] << 27);
  uint64_t tmp = t[3] >> 37;
  o[0] = t[0] ^ (tmp << 10) ^ (tmp << 4) ^ (tmp << 1) ^ tmp;
  o[1] = t[1];
  o[2] = t[2];
  o[3] = t[3] & UINT64_C(0x1fffffffff);
#else
#error "unsupported BRQC field"
#endif
}

static inline void pqf_mul(rbc_elt o, const rbc_elt a, const rbc_elt b) {
  rbc_elt_ur t;
  pqf_mul_raw(t, a, b);
  pqf_reduce(o, t);
}

static inline void pqf_sqr(rbc_elt o, const rbc_elt a) {
  rbc_elt_ur t;
  pqf_sqr_raw(t, a);
  pqf_reduce(o, t);
}

static inline void pqf_pow2(rbc_elt o, const rbc_elt a, unsigned k) {
  pqf_sqr(o, a);
  for (unsigned i = 1; i < k; ++i) pqf_sqr(o, o);
}

/* Itoh-Tsujii chain for a^(2^m-2), including zero -> zero.
 * All branches and loop bounds depend only on the compile-time field size. */
static inline void pqf_inv(rbc_elt o, const rbc_elt a) {
  const unsigned n = RBC_FIELD_M - 1;
  rbc_elt acc, t;
  unsigned k = 1;
  memcpy(acc, a, sizeof(acc));
  for (int bit = 30 - __builtin_clz(n); bit >= 0; --bit) {
    pqf_pow2(t, acc, k);
    pqf_mul(acc, t, acc);
    k *= 2;
    if ((n >> bit) & 1u) {
      pqf_sqr(t, acc);
      pqf_mul(acc, t, a);
      ++k;
    }
  }
  pqf_sqr(o, acc);
}
