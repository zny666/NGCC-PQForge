#!/usr/bin/env python3
"""Generate the vistrutith field overlay from the reference fields.c.

The reference multiplies are bit-serial with the modulus folded in at every step:
bf512_mul runs 512 iterations, each an 8-limb shift, a conditional fold, an 8-limb
mask and an 8-limb XOR - roughly 12800 instructions per multiply. bf512_mul_64 is
the same over 64 iterations, bf64_mul over 64 and bf8_mul over 8.

K3 enumerates scalar zbc and clmul/clmulh were verified to execute, so a
carry-less limb product replaces the whole bit loop:
  bf8_mul        1 clmul,        reduce mod x^8  +x^4+x^3+x+1
  bf64_mul       1 clmul+clmulh, reduce mod x^64 +x^4+x^3+x+1
  bf512_mul      8x8 clmul+clmulh, reduce mod x^512+x^8+x^5+x^2+1
  bf512_mul_64   8 clmul+clmulh, same modulus

Reduction uses x^N = m(x): P = L + x^N*H = L + H*m, with H*m the XOR of H shifted
by the modulus' nonzero exponents. For bf512 the exponents are {0,2,5,8}: H has
degree <= 510, so H*m reaches degree 518 and a second fold clears it (its high
part has <= 7 bits, and 7+8 < 512). For bf512_mul_64 the product has degree
<= 574, so H has degree <= 62 and H*m degree <= 70: one fold suffices. bf64 and
bf8 need two folds for the same reason (top 4 and top 3 bits respectively).

The two vistrutith parameter sets differ only in the header comment naming the
parameter, so one generator emits both and each keeps its own comment. Everything
else in fields.c is retained verbatim, including bf512_mul_bit and the sq_bit
XOR networks, which are already optimal.

Usage: python3 gen_fields_vistrutith.py [repo-root]
"""
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                    pathlib.Path(__file__).resolve().parents[3])
HERE = pathlib.Path(__file__).resolve().parent
REF = ROOT / "vendor/ngcc/sign-05/Implementations/Reference_Implementation"
PARAMS = ("vistrutith_d3_512f", "vistrutith_d3_512s")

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
"""

BF8 = """bf8_t bf8_mul(bf8_t lhs, bf8_t rhs) {
  const uint64_t p = pqf_clmul(lhs, rhs);
  /* degree <= 14: the top 7 bits fold to degree <= 10, then the top 3 bits of
   * that fold to degree <= 6, which stays inside 8 bits. */
  const uint64_t h = p >> 8;
  uint64_t l = (p & 0xffu) ^ h ^ (h << 1) ^ (h << 3) ^ (h << 4);
  const uint64_t h2 = l >> 8;
  l = (l & 0xffu) ^ h2 ^ (h2 << 1) ^ (h2 << 3) ^ (h2 << 4);
  return (bf8_t)(l & 0xffu);
}
"""

BF64 = """bf64_t bf64_mul(bf64_t lhs, bf64_t rhs) {
  const uint64_t lo = pqf_clmul(lhs, rhs);
  const uint64_t hi = pqf_clmulh(lhs, rhs);
  /* P = lo + x^64*hi = lo + hi*(x^4+x^3+x+1); degree <= 67, so the top 4 bits
   * fold once more into a value of degree <= 7. */
  const uint64_t t_lo = hi ^ (hi << 1) ^ (hi << 3) ^ (hi << 4);
  const uint64_t t_hi = (hi >> 63) ^ (hi >> 61) ^ (hi >> 60);
  return lo ^ t_lo ^ (t_hi ^ (t_hi << 1) ^ (t_hi << 3) ^ (t_hi << 4));
}
"""

BF512 = """bf512_t bf512_mul(bf512_t lhs, bf512_t rhs) {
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
"""

BF512_64 = """bf512_t bf512_mul_64(bf512_t lhs, bf64_t rhs) {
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
    for param in PARAMS:
        text = (REF / param / "fields.c").read_text()
        text = replace_function(text, "bf8_t bf8_mul(", BF8)
        text = replace_function(text, "bf64_t bf64_mul(", BF64)
        text = replace_function(text, "bf512_t bf512_mul(", BF512)
        text = replace_function(text, "bf512_t bf512_mul_64(", BF512_64)
        anchor = '#include "utils.h"'
        assert text.count(anchor) == 1
        text = text.replace(anchor, anchor + "\n" + HELPERS, 1)
        out = HERE / f"fields_{param}.c"
        out.write_text(text)
        print(out.name, len(text.splitlines()), "lines")


if __name__ == "__main__":
    main()
