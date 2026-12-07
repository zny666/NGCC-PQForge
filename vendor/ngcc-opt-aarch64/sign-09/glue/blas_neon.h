/* SPDX-License-Identifier: MIT */
#ifndef PQF_DOVE_BLAS_NEON_H
#define PQF_DOVE_BLAS_NEON_H
#include "blas.h"
#include <arm_neon.h>

static inline uint8x16_t dove_xtime(uint8x16_t x) {
  return veorq_u8(vshlq_n_u8(x, 1),
      vandq_u8(vreinterpretq_u8_s8(vshrq_n_s8(vreinterpretq_s8_u8(x), 7)),
                vdupq_n_u8(0x1b)));
}
/* Submission recipes define 1/2/3. Unspecified builds default to 128.
 * Preserve the predecessor table path for parameter groups outside this task. */
#if defined(DOVE_PARAM_SET) && (DOVE_PARAM_SET == 2 || DOVE_PARAM_SET == 3)
/* Valid for products of degree <= 11: one high-byte fold is enough. */
static inline uint8x8_t dove_tab_small8(uint8x8_t a,uint8x8_t b) {
  uint16x8_t p=vreinterpretq_u16_p16(vmull_p8(vreinterpret_p8_u8(a),vreinterpret_p8_u8(b)));
  uint16x8_t f=vreinterpretq_u16_p16(vmull_p8(vreinterpret_p8_u8(vshrn_n_u16(p,8)),vdup_n_p8(0x1b)));
  return vmovn_u16(veorq_u16(p,f));
}
static inline void dove_tabs(uint8x16_t *lo,uint8x16_t *hi,uint8_t b) {
  static const uint8_t indices[16]={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15};
  uint8x16_t ix=vld1q_u8(indices);
  uint8x8_t value=vdup_n_u8(b);
  uint8x8_t a=dove_tab_small8(vget_low_u8(ix),value);
  uint8x8_t c=dove_tab_small8(vget_high_u8(ix),value);
  *lo=vcombine_u8(a,c);
  *hi=vcombine_u8(dove_tab_small8(a,vdup_n_u8(16)),dove_tab_small8(c,vdup_n_u8(16)));
}

#else
static inline void dove_tabs(uint8x16_t *lo, uint8x16_t *hi, uint8_t b) {
  static const uint8_t indices[16] = {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15};
  uint8x16_t ix = vld1q_u8(indices), t = vdupq_n_u8(b), r = vdupq_n_u8(0);
  for (unsigned k = 0; k < 4; ++k) {
    uint8x16_t mask = vtstq_u8(ix, vdupq_n_u8(1u << k));
    r = veorq_u8(r, vandq_u8(mask, t));
    t = dove_xtime(t);
  }
  *lo = r;
  *hi = dove_xtime(dove_xtime(dove_xtime(dove_xtime(r))));
}
#endif
static inline uint8x16_t dove_lookup(uint8x16_t a, uint8x16_t lo, uint8x16_t hi) {
  return veorq_u8(vqtbl1q_u8(lo, vandq_u8(a, vdupq_n_u8(15))),
                  vqtbl1q_u8(hi, vshrq_n_u8(a, 4)));
}
static inline void dove_madd(uint8_t *d, const uint8_t *a, uint8_t b, unsigned n) {
  uint8x16_t lo, hi;
  dove_tabs(&lo, &hi, b);
  for (; n >= 16; n -= 16, d += 16, a += 16)
    vst1q_u8(d, veorq_u8(vld1q_u8(d), dove_lookup(vld1q_u8(a), lo, hi)));
  if (n >= 8) {
    uint8x8_t x = vget_low_u8(dove_lookup(vcombine_u8(vld1_u8(a),vdup_n_u8(0)),lo,hi));
    vst1_u8(d,veor_u8(vld1_u8(d),x));
    n -= 8; a += 8; d += 8;
  }
  if (n) {
    uint8_t tail[8] = {0}, product[8];
    memcpy(tail,a,n);
    vst1_u8(product,vget_low_u8(dove_lookup(
        vcombine_u8(vld1_u8(tail),vdup_n_u8(0)),lo,hi)));
    for (unsigned i=0;i<n;++i) d[i] ^= product[i];
  }
}
static inline void dove_scale(uint8_t *a, uint8_t b, unsigned n) {
  uint8x16_t lo, hi;
  dove_tabs(&lo, &hi, b);
  for (; n >= 16; n -= 16, a += 16)
    vst1q_u8(a, dove_lookup(vld1q_u8(a), lo, hi));
  if (n >= 8) {
    vst1_u8(a,vget_low_u8(dove_lookup(vcombine_u8(vld1_u8(a),vdup_n_u8(0)),lo,hi)));
    n -= 8; a += 8;
  }
  if (n) {
    uint8_t tail[8] = {0};
    memcpy(tail,a,n);
    vst1_u8(tail,vget_low_u8(dove_lookup(
        vcombine_u8(vld1_u8(tail),vdup_n_u8(0)),lo,hi)));
    memcpy(a,tail,n);
  }
}
#undef gf256v_madd
#undef gf256v_mul_scalar
#define gf256v_madd dove_madd
#define gf256v_mul_scalar dove_scale

static inline uint8x8_t dove_mul8(uint8x8_t a, uint8x8_t b) {
  uint16x8_t p = vreinterpretq_u16_p16(vmull_p8(
      vreinterpret_p8_u8(a), vreinterpret_p8_u8(b)));
  uint16x8_t f = vreinterpretq_u16_p16(vmull_p8(
      vreinterpret_p8_u8(vshrn_n_u16(p, 8)), vdup_n_p8(0x1b)));
  uint16x8_t g = vreinterpretq_u16_p16(vmull_p8(
      vreinterpret_p8_u8(vshrn_n_u16(f, 8)), vdup_n_p8(0x1b)));
  return vmovn_u16(veorq_u16(p, veorq_u16(f, g)));
}
static inline uint8_t dove_dot(const uint8_t *a, const uint8_t *b, size_t n) {
  uint8x8_t acc = vdup_n_u8(0);
  for (; n >= 8; n -= 8, a += 8, b += 8)
    acc = veor_u8(acc, dove_mul8(vld1_u8(a), vld1_u8(b)));
  uint8_t lanes[8], result = 0;
  vst1_u8(lanes, acc);
  for (unsigned i = 0; i < 8; ++i) result ^= lanes[i];
  for (size_t i = 0; i < n; ++i) result ^= gf256_mul(a[i], b[i]);
  return result;
}
#endif
