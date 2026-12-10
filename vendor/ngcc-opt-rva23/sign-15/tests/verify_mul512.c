#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "params.h"
#include "poly.h"

void pol_mul(poly *c, const poly *a, const poly *b);
void ref_pol_mul(poly *c, const poly *a, const poly *b);

/* the unchanged tail of poly.c references the auxiliary XOF; not exercised here */
int pseudoXOF(unsigned long long output_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *output)
{ (void)output_len_bits; (void)msg; (void)msg_len_bits; (void)output; abort(); return 0; }

static uint64_t rs = 0x9E3779B97F4A7C15ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

static poly a_, b_, c1_, c2_;

int main(void)
{
  int t, i, bad = 0, cases = 0;
  printf("N=%u Q=%u QBITS=%u\n", (unsigned)N, (unsigned)Q, (unsigned)QBITS);
  for (t = 0; t < 400; t++) {
    for (i = 0; i < N; i++) {
      a_.coeffs[i] = (int32_t)(rnd() % (2 * Q)) - (int32_t)Q;
      b_.coeffs[i] = (int32_t)(rnd() % (2 * Q)) - (int32_t)Q;
    }
    if (t < 4) {
      for (i = 0; i < N; i++) {
        a_.coeffs[i] = (t == 0) ? 0 : (t == 1) ? (Q - 1) : (t == 2) ? 1 : (int32_t)(rnd() % Q);
        b_.coeffs[i] = (t == 0) ? 0 : (t == 1) ? (Q - 1) : (t == 2) ? (int32_t)(rnd() % Q) : (Q - 1);
      }
    }
    ref_pol_mul(&c1_, &a_, &b_);
    pol_mul(&c2_, &a_, &b_);
    cases++;
    for (i = 0; i < N; i++)
      if (c1_.coeffs[i] != c2_.coeffs[i]) {
        if (bad < 5) printf("  MISMATCH t=%d i=%d ref=%d opt=%d\n", t, i, c1_.coeffs[i], c2_.coeffs[i]);
        bad++;
      }
    /* aliasing: c == a and c == b */
    c1_ = a_; c2_ = a_;
    ref_pol_mul(&c1_, &c1_, &b_); pol_mul(&c2_, &c2_, &b_);
    cases++;
    for (i = 0; i < N; i++) if (c1_.coeffs[i] != c2_.coeffs[i]) { if (bad < 8) printf("  ALIAS-A t=%d i=%d\n", t, i); bad++; }
    c1_ = b_; c2_ = b_;
    ref_pol_mul(&c1_, &a_, &c1_); pol_mul(&c2_, &a_, &c2_);
    cases++;
    for (i = 0; i < N; i++) if (c1_.coeffs[i] != c2_.coeffs[i]) { if (bad < 11) printf("  ALIAS-B t=%d i=%d\n", t, i); bad++; }
  }
  printf("%s: %d cases, fails=%d\n", bad ? "FAILED" : "ALL OK", cases, bad);
  return bad ? 1 : 0;
}
