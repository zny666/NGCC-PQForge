#!/usr/bin/env python3
"""Generate the uBlockith field overlay from the reference fields.c.

The reference bf256_mul is bit-serial: 256 iterations, each a 256-bit shift, a
conditional modulus fold, a bit mask and a 256-bit XOR - thousands of instructions
per multiply, and 59.5% of the ublockith_d3_256f reference flow. bf64_mul is the
same over 64 bits and bf256_mul_64 over 256x64.

K3 enumerates scalar zbc as well as zvbc, and clmul/clmulh were verified to
execute. A carry-less limb product replaces the whole bit loop:
  bf64_mul   1 clmul + 1 clmulh, then reduce mod x^64+x^4+x^3+x+1
  bf256_mul  4x4 clmul + clmulh, then reduce mod x^256+x^10+x^5+x^2+1
  bf256_mul_64  4 clmul + clmulh, same modulus

Reduction uses x^256 = m(x): P = L + x^256*H = L + H*m. H*m is formed as the XOR
of H shifted by the modulus' nonzero exponents (0,2,5,10); its top 10 bits T are
folded once more as T*m, whose degree is at most 19 and so stays in limb 0. For
bf64 the same argument gives a top-4-bit fold of degree at most 7. For
bf256_mul_64 the product has degree at most 318, so H*m has degree at most 72 and
no second fold is needed at all.

fields.c is byte-identical across the four ublockith parameter sets. Everything
else in it is retained verbatim.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REF = (ROOT / "vendor/ngcc/sign-05/Implementations/Reference_Implementation"
       / "ublockith_d3_256f/fields.c")

HELPERS = """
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
"""

BF64 = """bf64_t bf64_mul(bf64_t lhs, bf64_t rhs) {
  const uint64_t lo = pqf_clmul(lhs, rhs);
  const uint64_t hi = pqf_clmulh(lhs, rhs);
  /* P = lo + x^64*hi = lo + hi*(x^4+x^3+x+1); the product has degree <= 67, so
   * its top 4 bits fold once more into a value of degree <= 7. */
  const uint64_t t_lo = hi ^ (hi << 1) ^ (hi << 3) ^ (hi << 4);
  const uint64_t t_hi = (hi >> 63) ^ (hi >> 61) ^ (hi >> 60);
  return lo ^ t_lo ^ (t_hi ^ (t_hi << 1) ^ (t_hi << 3) ^ (t_hi << 4));
}
"""

BF256 = """bf256_t bf256_mul(bf256_t lhs, bf256_t rhs) {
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
"""

BF256_64 = """bf256_t bf256_mul_64(bf256_t lhs, bf64_t rhs) {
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
"""


def replace_function(t, signature, replacement):
    start = t.index(signature)
    i = t.index("{", start)
    depth = 0
    while True:
        if t[i] == "{":
            depth += 1
        elif t[i] == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    return t[:start] + replacement.rstrip("\n") + t[i + 1:]


def main():
    text = REF.read_text()
    text = replace_function(text, "bf64_t bf64_mul(", BF64)
    text = replace_function(text, "bf256_t bf256_mul(", BF256)
    text = replace_function(text, "bf256_t bf256_mul_64(", BF256_64)
    anchor = '#include "utils.h"'
    assert anchor in text
    text = text.replace(anchor, anchor + "\n" + HELPERS, 1)
    (HERE / "fields_clmul.c").write_text(text)
    print("fields_clmul.c:", len(text.splitlines()), "lines")


if __name__ == "__main__":
    main()
