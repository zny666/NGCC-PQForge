/*
 * Minimal field implementation for vistrutith_d3_512f.
 */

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

/* Fold p's bits >= 512 back into the low 8 limbs using x^512 = x^8+x^5+x^2+1.
 * p[8..15] is the high part; it is cleared, then XORed back shifted by each
 * modulus exponent. p[8] receives the carry out of limb 7. */
static inline void pqf_bf512_fold(uint64_t* p) {
  static const unsigned int shifts[4] = {0u, 2u, 5u, 8u};
  uint64_t h[8];
  for (unsigned int i = 0; i != 8; ++i) {
    h[i] = p[8 + i];
    p[8 + i] = 0;
  }
  for (unsigned int s = 0; s != 4; ++s) {
    const unsigned int k = shifts[s];
    uint64_t carry = 0;
    for (unsigned int i = 0; i != 8; ++i) {
      const uint64_t v = h[i];
      p[i] ^= k ? ((v << k) | carry) : v;
      if (k) carry = v >> (64u - k);
    }
    p[8] ^= carry;
  }
}


// GF(2^8): x^8 + x^4 + x^3 + x + 1
#define bf8_modulus (UINT8_C((1 << 4) | (1 << 3) | (1 << 1) | 1))
// GF(2^64): x^64 + x^4 + x^3 + x + 1
#define bf64_modulus (UINT64_C((1 << 4) | (1 << 3) | (1 << 1) | 1))
// GF(2^512): x^512 + x^8 + x^5 + x^2 + 1
#define bf512_modulus (UINT64_C((1 << 8) | (1 << 5) | (1 << 2) | 1))

uint8_t bits_sq(uint8_t x) {
  uint8_t res = set_bit(get_bit(x, 0) ^ get_bit(x, 4) ^ get_bit(x, 6), 0);
  res |= set_bit(get_bit(x, 4) ^ get_bit(x, 6) ^ get_bit(x, 7), 1);
  res |= set_bit(get_bit(x, 1) ^ get_bit(x, 5), 2);
  res |= set_bit(get_bit(x, 4) ^ get_bit(x, 5) ^ get_bit(x, 6) ^ get_bit(x, 7), 3);
  res |= set_bit(get_bit(x, 2) ^ get_bit(x, 4) ^ get_bit(x, 7), 4);
  res |= set_bit(get_bit(x, 5) ^ get_bit(x, 6), 5);
  res |= set_bit(get_bit(x, 3) ^ get_bit(x, 5), 6);
  res |= set_bit(get_bit(x, 6) ^ get_bit(x, 7), 7);
  return res;
}

bf8_t bf8_mul(bf8_t lhs, bf8_t rhs) {
  const uint64_t p = pqf_clmul(lhs, rhs);
  /* degree <= 14: the top 7 bits fold to degree <= 10, then the top 3 bits of
   * that fold to degree <= 6, which stays inside 8 bits. */
  const uint64_t h = p >> 8;
  uint64_t l = (p & 0xffu) ^ h ^ (h << 1) ^ (h << 3) ^ (h << 4);
  const uint64_t h2 = l >> 8;
  l = (l & 0xffu) ^ h2 ^ (h2 << 1) ^ (h2 << 3) ^ (h2 << 4);
  return (bf8_t)(l & 0xffu);
}

bf8_t bf8_square(bf8_t lhs) { return bf8_mul(lhs, lhs); }

/* Removed unused internal bf8_inv helper. */

bf64_t bf64_mul(bf64_t lhs, bf64_t rhs) {
  const uint64_t lo = pqf_clmul(lhs, rhs);
  const uint64_t hi = pqf_clmulh(lhs, rhs);
  /* P = lo + x^64*hi = lo + hi*(x^4+x^3+x+1); degree <= 67, so the top 4 bits
   * fold once more into a value of degree <= 7. */
  const uint64_t t_lo = hi ^ (hi << 1) ^ (hi << 3) ^ (hi << 4);
  const uint64_t t_hi = (hi >> 63) ^ (hi >> 61) ^ (hi >> 60);
  return lo ^ t_lo ^ (t_hi ^ (t_hi << 1) ^ (t_hi << 3) ^ (t_hi << 4));
}

#define bf64_bit_to_mask(value, bit) -((((uint64_t)(value)) >> (bit)) & 1)

static inline bf512_t bf512_and_64(bf512_t lhs, bf64_t rhs) {
  for (unsigned int i = 0; i < ARRAY_SIZE(lhs.values); ++i) {
    lhs.values[i] &= rhs;
  }
  return lhs;
}

static inline bf512_t bf512_shift_left_1(bf512_t value) {
  for (unsigned int i = ARRAY_SIZE(value.values) - 1; i; --i) {
    value.values[i] = (value.values[i] << 1) | (value.values[i - 1] >> 63);
  }
  value.values[0] <<= 1;
  return value;
}

static inline uint64_t bf512_bit_to_uint64_mask(bf512_t value, unsigned int bit) {
  const unsigned int byte_idx = bit / 64;
  const unsigned int bit_idx  = bit % 64;
  return -((BF_VALUE(value, byte_idx) >> bit_idx) & 1);
}

bf512_t bf512_mul(bf512_t lhs, bf512_t rhs) {
  uint64_t p[16] = {0};
  for (unsigned int j = 0; j != 8; ++j) {
    const uint64_t b = BF_VALUE(rhs, j);
    for (unsigned int i = 0; i != 8; ++i) {
      p[i + j] ^= pqf_clmul(BF_VALUE(lhs, i), b);
      p[i + j + 1] ^= pqf_clmulh(BF_VALUE(lhs, i), b);
    }
  }
  /* H has degree <= 510 so H*m reaches 518; the second fold's high part has
   * <= 7 bits and 7+8 < 512, so it clears completely. */
  pqf_bf512_fold(p);
  pqf_bf512_fold(p);
  bf512_t result;
  for (unsigned int i = 0; i != 8; ++i) {
    BF_VALUE(result, i) = p[i];
  }
  return result;
}

bf512_t bf512_mul_64(bf512_t lhs, bf64_t rhs) {
  uint64_t p[16] = {0};
  for (unsigned int i = 0; i != 8; ++i) {
    p[i] ^= pqf_clmul(BF_VALUE(lhs, i), rhs);
    p[i + 1] ^= pqf_clmulh(BF_VALUE(lhs, i), rhs);
  }
  /* Degree <= 574, so H has degree <= 62 and H*m degree <= 70: one fold. */
  pqf_bf512_fold(p);
  bf512_t result;
  for (unsigned int i = 0; i != 8; ++i) {
    BF_VALUE(result, i) = p[i];
  }
  return result;
}

bf512_t bf512_mul_bit(bf512_t lhs, uint8_t rhs) {
  return bf512_and_64(lhs, -((uint64_t)rhs & 1));
}

/* beta_8 powers for byte embedding over GF(2^8) (AES polynomial):
 * phi(x) = sum_{i=0}^7 bit_i(x) * beta_8^i in GF(2^512), where
 * m(beta_8)=beta_8^8+beta_8^4+beta_8^3+beta_8+1 = 0. */
static const bf512_t bf512_beta8_powers[7] = {
    BF512C(UINT64_C(0xd10a90dbfbf0ab48), UINT64_C(0xc6918a31b784e286),
           UINT64_C(0xfebe70692aade602), UINT64_C(0x5066d80aee92d170),
           UINT64_C(0x98f51080f5f0a16f), UINT64_C(0x40b1540ae406d71f),
           UINT64_C(0x3be042210fc776cb), UINT64_C(0xe33798f4ec1cbbd9)),
    BF512C(UINT64_C(0xe76ef44d9176df22), UINT64_C(0x7d1fb2306449111b),
           UINT64_C(0xd345568e76e43bfd), UINT64_C(0x0058b1372714488a),
           UINT64_C(0x5abe43a7a38b5ce7), UINT64_C(0xa8fac14641908164),
           UINT64_C(0x8b453f58ecaa6860), UINT64_C(0x90b4b2bd7d5eb34b)),
    BF512C(UINT64_C(0x5de7a890b1db560b), UINT64_C(0xb6da7d8cfc4655b2),
           UINT64_C(0x450a93e2819878ff), UINT64_C(0xe313e7568f4207d9),
           UINT64_C(0xd4b359f402b8ca64), UINT64_C(0xa2e2a68fd71ad70b),
           UINT64_C(0x649911d470a0dd8e), UINT64_C(0x115c71b3ad136af6)),
    BF512C(UINT64_C(0x90f919f67f1ad78d), UINT64_C(0x6c8dbac200ecd3fd),
           UINT64_C(0x457d75084032d706), UINT64_C(0x884fedda543343d6),
           UINT64_C(0xca49cdd28813911c), UINT64_C(0x5de65361fea67c4b),
           UINT64_C(0xbf332bd8e4e35cfc), UINT64_C(0x654cf25cb0d9ae37)),
    BF512C(UINT64_C(0x2eff156ce821019f), UINT64_C(0x6a39e71f9e3cbd72),
           UINT64_C(0xe557321029d41b62), UINT64_C(0x661a6e7b24083a60),
           UINT64_C(0xe7281c8ee3f3e0cf), UINT64_C(0x02fa4e5e83af7882),
           UINT64_C(0x6fc350cbe9a65b9a), UINT64_C(0xd086bbc0cdcf394b)),
    BF512C(UINT64_C(0x41d9e95e4cd6d730), UINT64_C(0x364da0b7797bf250),
           UINT64_C(0x77b0789a33f009af), UINT64_C(0x95dfd19dd7dc5eab),
           UINT64_C(0xa14c951a7a3c4a9c), UINT64_C(0xc6092d20657a7343),
           UINT64_C(0xce6130a3899fe693), UINT64_C(0x70332f02b47ce5e8)),
    BF512C(UINT64_C(0x1e939631ee83d266), UINT64_C(0xdf444abbf7cb73d1),
           UINT64_C(0x9cc0681d3346c163), UINT64_C(0xd6bf0917cfe93dca),
           UINT64_C(0xa6463b048676af7b), UINT64_C(0xba2e3cfb14bee82a),
           UINT64_C(0x82e8e82110bf7981), UINT64_C(0x82f9b7671760aded)),
};

bf512_t bf512_byte_combine(const bf512_t* x) {
  bf512_t out = x[0];
  for (unsigned int i = 1; i < 8; ++i) {
    out = bf512_add(out, bf512_mul(x[i], bf512_beta8_powers[i - 1]));
  }
  return out;
}

void bf512_sq_bit(bf512_t* out_tag, const bf512_t* in_tag) {
  out_tag[0] = bf512_add(in_tag[0], bf512_add(in_tag[4], in_tag[6]));
  out_tag[1] = bf512_add(in_tag[4], bf512_add(in_tag[6], in_tag[7]));
  out_tag[2] = bf512_add(in_tag[1], in_tag[5]);
  out_tag[3] = bf512_add(bf512_add(in_tag[4], in_tag[5]), bf512_add(in_tag[6], in_tag[7]));
  out_tag[4] = bf512_add(in_tag[2], bf512_add(in_tag[4], in_tag[7]));
  out_tag[5] = bf512_add(in_tag[5], in_tag[6]);
  out_tag[6] = bf512_add(in_tag[3], in_tag[5]);
  out_tag[7] = bf512_add(in_tag[6], in_tag[7]);
}

void bf512_sq_bit_inplace(bf512_t* tag) {
  tag[0]           = bf512_add(tag[0], bf512_add(tag[4], tag[6]));
  const bf512_t i1 = tag[1];
  tag[1]           = bf512_add(tag[4], bf512_add(tag[6], tag[7]));
  const bf512_t i2 = tag[2];
  tag[2]           = bf512_add(i1, tag[5]);
  const bf512_t i3 = tag[3];
  tag[3]           = bf512_add(bf512_add(tag[4], tag[5]), bf512_add(tag[6], tag[7]));
  tag[4]           = bf512_add(i2, bf512_add(tag[4], tag[7]));
  const bf512_t i5 = tag[5];
  tag[5]           = bf512_add(tag[5], tag[6]);
  const bf512_t i6 = tag[6];
  tag[6]           = bf512_add(i3, i5);
  tag[7]           = bf512_add(i6, tag[7]);
}

/* Removed unused internal bf512_byte_combine_sq helper. */

bf512_t bf512_byte_combine_bits(uint8_t x) {
  bf512_t out = bf512_from_bit(get_bit(x, 0));
  for (unsigned int i = 1; i < 8; ++i) {
    out = bf512_add(out, bf512_mul_bit(bf512_beta8_powers[i - 1], get_bit(x, i)));
  }
  return out;
}

bf512_t bf512_byte_combine_bits_sq(uint8_t x) {
  return bf512_byte_combine_bits(bits_sq(x));
}

static inline bf512_t bf512_dbl(bf512_t lhs) {
  const uint64_t mask = bf512_bit_to_uint64_mask(lhs, 511);
  lhs                 = bf512_shift_left_1(lhs);
  BF_VALUE(lhs, 0) ^= mask & bf512_modulus;
  return lhs;
}

bf512_t bf512_sum_poly(const bf512_t* xs) {
  bf512_t ret = xs[511];
  for (size_t i = 1; i < 512; ++i) {
    ret = bf512_add(bf512_dbl(ret), xs[511 - i]);
  }
  return ret;
}

bf512_t bf512_sum_poly_bits(const uint8_t* xs) {
  bf512_t ret = bf512_from_bit(ptr_get_bit(xs, 511));
  for (size_t i = 1; i < 512; ++i) {
    ret = bf512_add(bf512_dbl(ret), bf512_from_bit(ptr_get_bit(xs, 511 - i)));
  }
  return ret;
}
