/* SPDX-License-Identifier: MIT */
#include <arm_neon.h>
#define sydo_ref_field_mul_wide sydo_ref_field_mul_wide_predecessor
#define sydo_ref_field_muladd_wide sydo_ref_field_muladd_wide_predecessor
#include "uhash_core.c"
#undef sydo_ref_field_mul_wide
#undef sydo_ref_field_muladd_wide

static void wide_pmull(uint64_t p[17], const uint8_t *a, const uint8_t *b,
                       const sydo_ref_paramset_t *params) {
  uint64_t aw[8] = {0}, bw[8] = {0};
  size_t n = (params->secpar_bits + 63) / 64;
  memcpy(aw, a, sydo_ref_secpar_bytes(params));
  memcpy(bw, b, sydo_ref_secpar_bytes(params));
  memset(p, 0, 17*sizeof(*p));
  for (size_t i = 0; i < n; ++i)
    for (size_t j = 0; j < n; ++j) {
      uint64x2_t t = vreinterpretq_u64_p128(vmull_p64(aw[i],bw[j]));
      p[i+j] ^= vgetq_lane_u64(t,0);
      p[i+j+1] ^= vgetq_lane_u64(t,1);
    }
}
void sydo_ref_field_mul_wide(uint8_t *out, const uint8_t *a, const uint8_t *b,
                             const sydo_ref_paramset_t *params) {
  uint64_t p[17];
  wide_pmull(p,a,b,params);
  memcpy(out,p,2*sydo_ref_secpar_bytes(params));
}
void sydo_ref_field_muladd_wide(uint8_t *out, const uint8_t *a, const uint8_t *b,
                                const sydo_ref_paramset_t *params) {
  uint64_t p[17];
  wide_pmull(p,a,b,params);
  const uint8_t *raw = (const uint8_t *)p;
  for (size_t i = 0; i < 2*sydo_ref_secpar_bytes(params); ++i) out[i] ^= raw[i];
}
