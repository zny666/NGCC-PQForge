/* Keep the 64/256-bit fields used by uBlock signatures;
 * remove the unused AES/SM4/128-bit chain, including its faulty PCLMUL helper. */
#include "fields.h"
#include "utils.h"

/* Scalar carry-less multiply (zbc). Verified present and executing on the target. */
static inline uint64_t pqf_clmul(uint64_t a, uint64_t b) {
  uint64_t r;
  __asm__("clmul %0,%1,%2" : "=r"(r) : "r"(a), "r"(b));
  return r;
}
static inline uint64_t pqf_clmulh(uint64_t a, uint64_t b) {
  uint64_t r;
  __asm__("clmulh %0,%1,%2" : "=r"(r) : "r"(a), "r"(b));
  return r;
}


// GF(2^64): X^64 + X^4 + X^3 + X + 1.
#define bf64_modulus (UINT64_C((1 << 4) | (1 << 3) | (1 << 1) | 1))
// GF(2^256): X^256 + X^10 + X^5 + X^2 + 1.
#define bf256_modulus (UINT64_C((1 << 10) | (1 << 5) | (1 << 2) | 1))

// GF(2^64) implementation

bf64_t bf64_mul(bf64_t lhs, bf64_t rhs) {
  const uint64_t lo = pqf_clmul(lhs, rhs);
  const uint64_t hi = pqf_clmulh(lhs, rhs);
  /* P = lo + x^64*hi = lo + hi*(x^4+x^3+x+1); the product has degree <= 67, so
   * its top 4 bits fold once more into a value of degree <= 7. */
  const uint64_t t_lo = hi ^ (hi << 1) ^ (hi << 3) ^ (hi << 4);
  const uint64_t t_hi = (hi >> 63) ^ (hi >> 61) ^ (hi >> 60);
  return lo ^ t_lo ^ (t_hi ^ (t_hi << 1) ^ (t_hi << 3) ^ (t_hi << 4));
}

#define bf64_bit_to_mask(value, bit) -((((uint64_t)(value)) >> (bit)) & 1)

static inline bf256_t bf256_and_64(bf256_t lhs, bf64_t rhs) {
  for (unsigned int i = 0; i != ARRAY_SIZE(lhs.values); ++i) {
    lhs.values[i] &= rhs;
  }
  return lhs;
}

static inline bf256_t bf256_shift_left_1(bf256_t value) {
  value.values[3] = (value.values[3] << 1) | (value.values[2] >> 63);
  value.values[2] = (value.values[2] << 1) | (value.values[1] >> 63);
  value.values[1] = (value.values[1] << 1) | (value.values[0] >> 63);
  value.values[0] = value.values[0] << 1;
  return value;
}

static inline uint64_t bf256_bit_to_uint64_mask(bf256_t value,
                                                                              unsigned int bit) {
  const unsigned int byte_idx = bit / 64;
  const unsigned int bit_idx  = bit % 64;

  return -((BF_VALUE(value, byte_idx) >> bit_idx) & 1);
}

bf256_t bf256_mul(bf256_t lhs, bf256_t rhs) {
  uint64_t p[8] = {0};
  for (unsigned int j = 0; j != 4; ++j) {
    const uint64_t b = BF_VALUE(rhs, j);
    for (unsigned int i = 0; i != 4; ++i) {
      p[i + j] ^= pqf_clmul(BF_VALUE(lhs, i), b);
      p[i + j + 1] ^= pqf_clmulh(BF_VALUE(lhs, i), b);
    }
  }
  /* H*m as XOR of H shifted by the modulus exponents 0,2,5,10. */
  static const unsigned int shifts[4] = {0u, 2u, 5u, 10u};
  uint64_t t[5] = {0};
  for (unsigned int s = 0; s != 4; ++s) {
    const unsigned int k = shifts[s];
    for (unsigned int i = 0; i != 4; ++i) {
      uint64_t v = p[4 + i] << k;
      if (k != 0u && i != 0u) {
        v |= p[4 + i - 1] >> (64u - k);
      }
      t[i] ^= v;
    }
    if (k != 0u) {
      t[4] ^= p[7] >> (64u - k);
    }
  }
  bf256_t result;
  for (unsigned int i = 0; i != 4; ++i) {
    BF_VALUE(result, i) = p[i] ^ t[i];
  }
  /* t[4] holds at most 10 bits, so t[4]*m has degree <= 19 and stays in limb 0. */
  const uint64_t top = t[4];
  BF_VALUE(result, 0) ^= top ^ (top << 2) ^ (top << 5) ^ (top << 10);
  return result;
}

bf256_t bf256_mul_64(bf256_t lhs, bf64_t rhs) {
  uint64_t p[5] = {0};
  for (unsigned int i = 0; i != 4; ++i) {
    p[i] ^= pqf_clmul(BF_VALUE(lhs, i), rhs);
    p[i + 1] ^= pqf_clmulh(BF_VALUE(lhs, i), rhs);
  }
  /* Degree <= 318, so p[4]*m has degree <= 72: one fold, all inside 256 bits. */
  const uint64_t h = p[4];
  bf256_t result;
  BF_VALUE(result, 0) = p[0] ^ h ^ (h << 2) ^ (h << 5) ^ (h << 10);
  BF_VALUE(result, 1) = p[1] ^ (h >> 62) ^ (h >> 59) ^ (h >> 54);
  BF_VALUE(result, 2) = p[2];
  BF_VALUE(result, 3) = p[3];
  return result;
}

bf256_t bf256_mul_bit(bf256_t lhs, uint8_t rhs) {
  return bf256_and_64(lhs, -((uint64_t)rhs & 1));
}

static inline bf256_t bf256_dbl(bf256_t lhs) {
  uint64_t mask = bf256_bit_to_uint64_mask(lhs, 256 - 1);
  lhs           = bf256_shift_left_1(lhs);
  BF_VALUE(lhs, 0) ^= mask & bf256_modulus;
  return lhs;
}

bf256_t bf256_sum_poly(const bf256_t* xs) {
  bf256_t ret = xs[256 - 1];
  for (size_t i = 1; i < 256; ++i) {
    ret = bf256_add(bf256_dbl(ret), xs[256 - 1 - i]);
  }
  return ret;
}

bf256_t bf256_sum_poly_bits(const uint8_t* xs) {
  bf256_t ret = bf256_from_bit(ptr_get_bit(xs, 256 - 1));
  for (size_t i = 1; i < 256; ++i) {
    ret = bf256_add(bf256_dbl(ret), bf256_from_bit(ptr_get_bit(xs, 256 - 1 - i)));
  }
  return ret;
}
