/*
 * SPDX-License-Identifier: MIT
 * GF(2^160) PMULL product; the reference reduction remains authoritative.
 */
#include <arm_neon.h>

#define sydo_ref_field_mul sydo_ref_field_mul_predecessor
#include "../../../../ngcc/sign-28/Implementations/Reference_Implementation/sydo_160f/src/field.c"
#undef sydo_ref_field_mul

void sydo_ref_field_mul(uint8_t* out, const uint8_t* a, const uint8_t* b,
                        const sydo_ref_paramset_t* params) {
  if (params->secpar_bits != 160u) {
    sydo_ref_field_mul_predecessor(out, a, b, params);
    return;
  }
  const uint64_t aw[3] = {load64_le_local(a, 8u), load64_le_local(a + 8u, 8u),
                          load64_le_local(a + 16u, 4u) & UINT64_C(0xffffffff)};
  const uint64_t bw[3] = {load64_le_local(b, 8u), load64_le_local(b + 8u, 8u),
                          load64_le_local(b + 16u, 4u) & UINT64_C(0xffffffff)};
  uint64_t product[17] = {0};
  for (size_t i = 0; i < 3u; ++i) {
    for (size_t j = 0; j < 3u; ++j) {
      const uint64x2_t p = vreinterpretq_u64_p128(vmull_p64((poly64_t)aw[i],
                                                          (poly64_t)bw[j]));
      product[i + j] ^= vgetq_lane_u64(p, 0);
      product[i + j + 1u] ^= vgetq_lane_u64(p, 1);
    }
  }
  field_reduce_words(product, 7u, 160u, (1u << 5) | (1u << 4) | (1u << 3) | 1u);
  store64_le_local(out, product[0], 8u);
  store64_le_local(out + 8u, product[1], 8u);
  store64_le_local(out + 16u, product[2], 4u);
}
