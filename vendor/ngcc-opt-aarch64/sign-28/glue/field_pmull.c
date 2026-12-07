/* SPDX-License-Identifier: MIT */
#include <arm_neon.h>
#define sydo_ref_field_mul sydo_ref_field_mul_predecessor
#include "../../../ngcc/sign-28/Implementations/Reference_Implementation/sydo_160f/src/field.c"
#undef sydo_ref_field_mul

void sydo_ref_field_mul(uint8_t *out, const uint8_t *a, const uint8_t *b,
                       const sydo_ref_paramset_t *params) {
  const size_t bits = params->secpar_bits;
  const size_t bytes = sydo_ref_secpar_bytes(params);
  const size_t n = (bits + 63) / 64;
  uint64_t aw[8] = {0}, bw[8] = {0}, p[17] = {0};
  for (size_t i = 0; i < n; ++i) {
    aw[i] = load64_le_local(a + 8*i, bytes - 8*i);
    bw[i] = load64_le_local(b + 8*i, bytes - 8*i);
  }
  for (size_t i = 0; i < n; ++i)
    for (size_t j = 0; j < n; ++j) {
      uint64x2_t t = vreinterpretq_u64_p128(vmull_p64(aw[i], bw[j]));
      p[i+j] ^= vgetq_lane_u64(t, 0);
      p[i+j+1] ^= vgetq_lane_u64(t, 1);
    }
  field_reduce_words(p, 2*n+1, bits, sydo_ref_field_modulus(params));
  for (size_t i = 0; i < n; ++i)
    store64_le_local(out + 8*i, p[i], bytes - 8*i);
}
