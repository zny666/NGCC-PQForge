/*
 * SPDX-License-Identifier: MIT
 * Carryless products preserve the reference field polynomials and limb order.
 */
#include <arm_neon.h>

static inline void pqf_poly64(uint64_t* hi, uint64_t* lo, uint64_t a, uint64_t b) {
  uint64x2_t z = vreinterpretq_u64_p128(vmull_p64(a, b));
  *lo = vgetq_lane_u64(z, 0);
  *hi = vgetq_lane_u64(z, 1);
}

static inline bf160_t pqf_reduce160(const uint64_t p[6]) {
  const uint64_t h0 = (p[2] >> 32) | (p[3] << 32);
  const uint64_t h1 = (p[3] >> 32) | (p[4] << 32);
  const uint64_t h2 = (p[4] >> 32) | (p[5] << 32);
  uint64_t r0 = p[0] ^ h0 ^ (h0 << 2) ^ (h0 << 3) ^ (h0 << 5);
  const uint64_t r1 = p[1] ^ h1 ^ (h1 << 2) ^ (h1 << 3) ^ (h1 << 5) ^
                      (h0 >> 62) ^ (h0 >> 61) ^ (h0 >> 59);
  const uint64_t r2 = (p[2] & UINT64_C(0xffffffff)) ^ h2 ^
                      (h2 << 2) ^ (h2 << 3) ^ (h2 << 5) ^
                      (h1 >> 62) ^ (h1 >> 61) ^ (h1 >> 59);
  const uint64_t top = r2 >> 32;
  r0 ^= top ^ (top << 2) ^ (top << 3) ^ (top << 5);
  bf160_t r = BF160C(0, 0, 0);
  BF_VALUE(r, 0) = r0;
  BF_VALUE(r, 1) = r1;
  BF_VALUE(r, 2) = r2 & UINT64_C(0xffffffff);
  return r;
}

static inline bf160_t pqf_mul160(bf160_t a, bf160_t b) {
  uint64_t x[3] = {BF_VALUE(a, 0), BF_VALUE(a, 1),
                    BF_VALUE(a, 2) & UINT64_C(0xffffffff)};
  uint64_t y[3] = {BF_VALUE(b, 0), BF_VALUE(b, 1),
                    BF_VALUE(b, 2) & UINT64_C(0xffffffff)};
  uint64_t lo[3], hi[3], p[6] = {0};
  for (unsigned i = 0; i < 3; ++i) {
    pqf_poly64(&hi[i], &lo[i], x[i], y[i]);
    p[2 * i] ^= lo[i];
    p[2 * i + 1] ^= hi[i];
  }
  for (unsigned i = 0; i < 3; ++i) {
    for (unsigned j = i + 1; j < 3; ++j) {
      uint64_t l, h;
      pqf_poly64(&h, &l, x[i] ^ x[j], y[i] ^ y[j]);
      p[i + j] ^= l ^ lo[i] ^ lo[j];
      p[i + j + 1] ^= h ^ hi[i] ^ hi[j];
    }
  }
  return pqf_reduce160(p);
}

static inline bf160_t pqf_mul160_64(bf160_t a, bf64_t b) {
  uint64_t p[6] = {0}, l, h;
  for (unsigned i = 0; i < 3; ++i) {
    uint64_t x = BF_VALUE(a, i);
    if (i == 2) x &= UINT64_C(0xffffffff);
    pqf_poly64(&h, &l, x, b);
    p[i] ^= l;
    p[i + 1] ^= h;
  }
  return pqf_reduce160(p);
}

static inline bf64_t pqf_mul64(bf64_t a, bf64_t b) {
  uint64_t l, h;
  pqf_poly64(&h, &l, a, b);
  l ^= h ^ (h << 1) ^ (h << 3) ^ (h << 4);
  h = (h >> 63) ^ (h >> 61) ^ (h >> 60);
  return l ^ h ^ (h << 1) ^ (h << 3) ^ (h << 4);
}
