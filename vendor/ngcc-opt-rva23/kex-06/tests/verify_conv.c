#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "params.h"
#include "poly.h"
#include "toom.h"
#include "fips202.h"
#include "crypto_stream_chacha20.h"

void poly_convolution(poly *r, const poly *a, const poly *b);

/* stubs: the test only exercises poly_convolution */
void shake128_absorb(uint64_t *s, const unsigned char *in, unsigned int inlen)
{ (void)s; (void)in; (void)inlen; abort(); }
void shake128_squeezeblocks(unsigned char *out, unsigned long long nblocks, uint64_t *s)
{ (void)out; (void)nblocks; (void)s; abort(); }
int crypto_stream_chacha20(unsigned char *c, unsigned long long clen,
                           const unsigned char *n, const unsigned char *k)
{ (void)c; (void)clen; (void)n; (void)k; abort(); return 0; }

static void ref_conv(poly *r, const poly *a, const poly *b)
{
  int n = PARAM_N, rlen = 2 * n - 1, i;
  static int64_t aa[PARAM_N], bb[PARAM_N], prod[2 * PARAM_N];
  for (i = 0; i < n; i++) { aa[i] = a->coeffs[i]; bb[i] = b->coeffs[i]; }
  toom4_mul(prod, aa, bb, n);
  for (i = 0; i < n; i++) {
    int64_t v = prod[i];
    if (i + n < rlen) v -= prod[i + n];
    r->coeffs[i] = (uint16_t)(v & (PARAM_Q - 1));
  }
}

/* independent exact schoolbook, no Toom at all */
static void school_conv(poly *r, const poly *a, const poly *b)
{
  int n = PARAM_N, i, j;
  static int64_t prod[2 * PARAM_N];
  memset(prod, 0, sizeof(prod));
  for (i = 0; i < n; i++)
    for (j = 0; j < n; j++)
      prod[i + j] += (int64_t)a->coeffs[i] * (int64_t)b->coeffs[j];
  for (i = 0; i < n; i++) {
    int64_t v = prod[i];
    if (i + n < 2 * n - 1) v -= prod[i + n];
    r->coeffs[i] = (uint16_t)(v & (PARAM_Q - 1));
  }
}

static uint64_t rs = 0x243F6A8885A308D3ULL;
static uint64_t rnd(void)
{
  rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}

static int check(const poly *a, const poly *b, const char *tag, int use_school)
{
  poly g, w;
  int i, bad = 0;
  poly_convolution(&g, a, b);
  if (use_school) school_conv(&w, a, b); else ref_conv(&w, a, b);
  for (i = 0; i < PARAM_N; i++)
    if (g.coeffs[i] != w.coeffs[i]) {
      if (bad < 4)
        printf("  MISMATCH %s i=%d got=%u want=%u\n", tag, i, g.coeffs[i], w.coeffs[i]);
      bad++;
    }
  if (bad) printf("FAIL %s: %d/%d\n", tag, bad, PARAM_N);
  return bad;
}

int main(void)
{
  static poly a, b;
  int t, i, fails = 0;
  printf("PARAM_N=%d PARAM_Q=%d\n", PARAM_N, PARAM_Q);

  memset(&a, 0, sizeof(a)); memset(&b, 0, sizeof(b));
  fails += check(&a, &b, "zero", 1);

  for (i = 0; i < PARAM_N; i++) { a.coeffs[i] = PARAM_Q - 1; b.coeffs[i] = PARAM_Q - 1; }
  fails += check(&a, &b, "all-max", 1);

  for (i = 0; i < PARAM_N; i++) { a.coeffs[i] = 1; b.coeffs[i] = 1; }
  fails += check(&a, &b, "all-one", 1);

  memset(&a, 0, sizeof(a)); memset(&b, 0, sizeof(b));
  a.coeffs[0] = 1; b.coeffs[PARAM_N - 1] = 1;
  fails += check(&a, &b, "impulse", 1);

  for (i = 0; i < PARAM_N; i++) { a.coeffs[i] = (uint16_t)(i & 1 ? PARAM_Q - 1 : 0); b.coeffs[i] = (uint16_t)(i & 1 ? 0 : PARAM_Q - 1); }
  fails += check(&a, &b, "alternating", 1);

  for (t = 0; t < 40; t++) {
    for (i = 0; i < PARAM_N; i++) {
      a.coeffs[i] = (uint16_t)(rnd() % PARAM_Q);
      b.coeffs[i] = (uint16_t)(rnd() % PARAM_Q);
    }
    fails += check(&a, &b, "random-q", t < 8);
  }
  /* full 16-bit inputs: stronger than the real domain */
  for (t = 0; t < 12; t++) {
    for (i = 0; i < PARAM_N; i++) {
      a.coeffs[i] = (uint16_t)rnd();
      b.coeffs[i] = (uint16_t)rnd();
    }
    fails += check(&a, &b, "random-16bit", t < 4);
  }
  printf("%s (fails=%d)\n", fails ? "FAILED" : "ALL OK", fails);
  return fails ? 1 : 0;
}