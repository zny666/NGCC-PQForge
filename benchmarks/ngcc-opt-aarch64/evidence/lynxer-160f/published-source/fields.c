/*
 * SPDX-License-Identifier: MIT
 * Parameter-local GF(2^160) carryless multiplication.
 */
#include <arm_neon.h>
#include "../../../../ngcc/sign-14/Implementations/Reference_Implementation/Lynxer-160f/fields.h"

static bf160_t pqf_reference_mul(bf160_t lhs, bf160_t rhs);
static bf160_t pqf_reference_mul_64(bf160_t lhs, bf64_t rhs);
#define bf160_mul pqf_reference_mul
#define bf160_mul_64 pqf_reference_mul_64
#include "../../../../ngcc/sign-14/Implementations/Reference_Implementation/Lynxer-160f/fields.c"
#undef bf160_mul
#undef bf160_mul_64

static inline bf160_t pqf_mul160(bf160_t lhs, bf160_t rhs) {
  uint64_t p[6] = {0};
  const uint64_t a[3] = {BF_VALUE(lhs, 0), BF_VALUE(lhs, 1),
                          BF_VALUE(lhs, 2) & UINT64_C(0xffffffff)};
  const uint64_t b[3] = {BF_VALUE(rhs, 0), BF_VALUE(rhs, 1),
                          BF_VALUE(rhs, 2) & UINT64_C(0xffffffff)};
  for (unsigned int i = 0; i < 3; ++i) {
    for (unsigned int j = 0; j < 3; ++j) {
      const uint64x2_t z = vreinterpretq_u64_p128(vmull_p64(a[i], b[j]));
      p[i + j] ^= vgetq_lane_u64(z, 0);
      p[i + j + 1] ^= vgetq_lane_u64(z, 1);
    }
  }

  /* Fold at bit 160 with x^160 = x^5 + x^3 + x^2 + 1. */
  const uint64_t h[3] = {(p[2] >> 32) | (p[3] << 32),
                          (p[3] >> 32) | (p[4] << 32),
                          (p[4] >> 32) | (p[5] << 32)};
  uint64_t r[3] = {p[0] ^ h[0], p[1] ^ h[1],
                    (p[2] & UINT64_C(0xffffffff)) ^ h[2]};
  const unsigned int shifts[3] = {2, 3, 5};
  for (unsigned int k = 0; k < 3; ++k) {
    const unsigned int s = shifts[k];
    r[0] ^= h[0] << s;
    r[1] ^= (h[1] << s) | (h[0] >> (64 - s));
    r[2] ^= (h[2] << s) | (h[1] >> (64 - s));
  }
  const uint64_t top = r[2] >> 32;
  r[0] ^= top ^ (top << 2) ^ (top << 3) ^ (top << 5);
  bf160_t result = BF160C(0, 0, 0);
  BF_VALUE(result, 0) = r[0];
  BF_VALUE(result, 1) = r[1];
  BF_VALUE(result, 2) = r[2] & UINT64_C(0xffffffff);
  return result;
}

bf160_t bf160_mul(bf160_t lhs, bf160_t rhs) {
  return pqf_mul160(lhs, rhs);
}

bf160_t bf160_mul_64(bf160_t lhs, bf64_t rhs) {
  return pqf_mul160(lhs, bf160_from_bf64(rhs));
}
