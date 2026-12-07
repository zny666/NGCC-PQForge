/* SPDX-License-Identifier: MIT */
#define gf256v_set_zero dove_reference_set_zero
#include "blas_neon.h"
#undef gf256v_add
#undef gf256v_madd
#undef gf256v_mul_scalar
#undef gf256v_set_zero
#undef gf256v_conditional_add
#include "gf256.h"
uint8_t gf256_add(uint8_t a, uint8_t b) { return a ^ b; }
uint8_t gf256_dot(const uint8_t *a, const uint8_t *b, size_t n) {
  return dove_dot(a,b,n);
}
void gf256v_madd(uint8_t *d, const uint8_t *a, uint8_t b, unsigned n) {
  dove_madd(d,a,b,n);
}
void gf256v_mul_scalar(uint8_t *a, uint8_t b, unsigned n) { dove_scale(a,b,n); }
void gf256v_set_zero(uint8_t *a, unsigned n) { memset(a,0,n); }
void gf256v_add(uint8_t *d, const uint8_t *a, unsigned n) {
  for (; n >= 16; n -= 16, d += 16, a += 16)
    vst1q_u8(d,veorq_u8(vld1q_u8(d),vld1q_u8(a)));
  for (unsigned i = 0; i < n; ++i) d[i] ^= a[i];
}
void gf256v_conditional_add(uint8_t *d, uint8_t c, const uint8_t *a, unsigned n) {
  const uint8_t mask = (uint8_t)(0u-c);
  for (; n >= 16; n -= 16, d += 16, a += 16)
    vst1q_u8(d,veorq_u8(vld1q_u8(d),vandq_u8(vld1q_u8(a),vdupq_n_u8(mask))));
  for (unsigned i = 0; i < n; ++i) d[i] ^= a[i] & mask;
}
