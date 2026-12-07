#include "poly.h"
#include "reduce.h"
#include "randombytes.h"
#include "fips202.h"
#include "crypto_stream_chacha20.h"
#include "toom.h"
#include <string.h>

/* ================================================================
 * Internal serialization: each q-domain coefficient is stored in
 * exactly 16 bits (2 bytes). Public/message labels use separate
 * p-packed serialization in nike.c.
 * ================================================================ */

void poly_frombytes(poly *r, const unsigned char *a)
{
  int i;
  for(i = 0; i < PARAM_N; i++)
    r->coeffs[i] = ((uint16_t)a[2*i]) | ((uint16_t)a[2*i+1] << 8);
}

void poly_tobytes(unsigned char *r, const poly *p)
{
  int i;
  uint16_t t;
  for(i = 0; i < PARAM_N; i++)
  {
    t = p->coeffs[i] & (PARAM_Q - 1);
    r[2*i]   = t & 0xFF;
    r[2*i+1] = (t >> 8) & 0xFF;
  }
}

/* ================================================================
 * Uniform sampling over Z_q.
 *
 * Two paths:
 *   - q == 8192 = 2^13: compact 13-bit unpacking (100% acceptance,
 *     since every 13-bit chunk is already uniform mod 2^13).
 *   - otherwise: legacy 16-bit rejection sampling.
 * ================================================================ */

void poly_uniform(poly *a, const unsigned char *seed)
{
  uint64_t state[25];
  shake128_absorb(state, seed, NIKE_SEEDBYTES);

#if PARAM_Q == 8192
  /* -------- compact 13-bit unpacking (acceptance = 100%) -------- */
  {
    unsigned int ctr = 0;
    unsigned int buf_pos = SHAKE128_RATE;  /* force initial squeeze */
    unsigned int bits_in_acc = 0;
    uint32_t acc = 0;
    uint8_t buf[SHAKE128_RATE];

    while (ctr < PARAM_N) {
      /* refill buffer one rate-block at a time */
      if (buf_pos >= SHAKE128_RATE) {
        shake128_squeezeblocks(buf, 1, state);
        buf_pos = 0;
      }

      /* ingest one byte (8 bits) */
      acc |= (uint32_t)buf[buf_pos++] << bits_in_acc;
      bits_in_acc += 8;

      /* emit coefficients whenever we have >= 13 bits */
      while (bits_in_acc >= 13 && ctr < PARAM_N) {
        a->coeffs[ctr++] = (uint16_t)(acc & 0x1FFF);
        acc >>= 13;
        bits_in_acc -= 13;
      }
    }
  }
#else
  /* -------- legacy 16-bit rejection sampling -------- */
  {
    unsigned int pos = 0, ctr = 0;
    uint16_t val;
    unsigned int nblocks = 16;
    uint8_t buf[SHAKE128_RATE * nblocks];

    shake128_squeezeblocks((unsigned char *)buf, nblocks, state);

    while (ctr < PARAM_N) {
      val = buf[pos] | ((uint16_t)buf[pos+1] << 8);
#if PARAM_Q < 65536
      if (val < PARAM_Q)
        a->coeffs[ctr++] = val;
#else
      a->coeffs[ctr++] = val;
#endif
      pos += 2;
      if (pos > SHAKE128_RATE * nblocks - 2) {
        nblocks = 1;
        shake128_squeezeblocks((unsigned char *)buf, nblocks, state);
        pos = 0;
      }
    }
  }
#endif
}

/* ================================================================
 * Noise sampling: centered binomial Binomial(2*PARAM_K) - PARAM_K
 * For PARAM_K = 2: sum of 4 random bits - 2, range [-2, 2]
 * ================================================================ */

static unsigned int noise_bit(const unsigned char *buf, unsigned int pos)
{
  return (unsigned int)((buf[pos >> 3] >> (pos & 7)) & 1);
}

void poly_getnoise(poly *r, const unsigned char *seed, unsigned char nonce)
{
  enum { NOISE_BYTES = (PARAM_N * 2 * PARAM_K + 7) / 8 };
  unsigned char buf[NOISE_BYTES];
  unsigned char n[8];
  unsigned int bitpos = 0;
  int i, j;

  for(i = 1; i < 8; i++)
    n[i] = 0;
  n[0] = nonce;

  crypto_stream_chacha20(buf, NOISE_BYTES, n, seed);

  for(i = 0; i < PARAM_N; i++)
  {
    unsigned int a = 0;
    unsigned int b = 0;
    int centered;

    for(j = 0; j < PARAM_K; j++)
      a += noise_bit(buf, bitpos++);
    for(j = 0; j < PARAM_K; j++)
      b += noise_bit(buf, bitpos++);

    centered = (int)a - (int)b;
    r->coeffs[i] = (uint16_t)((centered + PARAM_Q) & (PARAM_Q - 1));
  }

  memset(buf, 0, sizeof(buf));
}

/* ================================================================
 * Negacyclic convolution in Z_q[x]/(x^n+1)
 *
 * The reference evaluates the full integer product with a recursive
 * Toom-Cook-4 over int64_t, then folds modulo x^n+1.  Since q = 2^13
 * divides 2^16, every intermediate quantity may be carried modulo
 * 2^16 in 16-bit lanes: Toom's exact divisions become multiplies by
 * the odd modular inverses, and the final `& (q-1)` selects the same
 * low 13 bits.  This mirrors the verified MAMBA-Viper assembly.
 *
 * Toom-Cook is applied only once, at the top level, where the seven
 * point-products are computed exactly modulo 2^16 by overlapping
 * 64x64 schoolbook blocks.  Recursing into Toom would lose three bits
 * per level in the /12 step, which is not exact modulo 2^16, while
 * one level only needs the product modulo q = 2^13.
 * ================================================================ */

void pqf_nike_eval7(uint16_t *dst, const uint16_t *src, unsigned k);
void pqf_nike_interp7(uint16_t *out, const uint16_t *p, unsigned k);
void pqf_nike_conv64_acc(uint16_t *out, const uint16_t *a, const uint16_t *b);

static void nike_conv_exact(uint16_t *out, const uint16_t *a,
                            const uint16_t *b, int n)
{
  int blocks = n >> 6;
  int u, v;

  memset(out, 0, (size_t)(2 * n) * sizeof(uint16_t));
  for (u = 0; u < blocks; ++u)
    for (v = 0; v < blocks; ++v)
      pqf_nike_conv64_acc(out + 64 * (u + v), a + 64 * u, b + 64 * v);
}

void poly_convolution(poly *r, const poly *a, const poly *b)
{
  int i, m;
  int n = PARAM_N;
  int k = n >> 2;
  uint16_t eva[7 * (PARAM_N / 4)] __attribute__((aligned(16)));
  uint16_t evb[7 * (PARAM_N / 4)] __attribute__((aligned(16)));
  uint16_t pe[7 * (PARAM_N / 2)] __attribute__((aligned(16)));
  uint16_t prod[2 * PARAM_N] __attribute__((aligned(16)));

  pqf_nike_eval7(eva, a->coeffs, (unsigned)k);
  pqf_nike_eval7(evb, b->coeffs, (unsigned)k);
  for (m = 0; m < 7; ++m)
    nike_conv_exact(pe + m * 2 * k, eva + m * k, evb + m * k, k);

  memset(prod, 0, sizeof(prod));
  pqf_nike_interp7(prod, pe, (unsigned)k);

  /* Fold into Z_q[x]/(x^n+1): r[i] = prod[i] - prod[i+n] mod 2^16. */
  for(i = 0; i < n; i++)
    r->coeffs[i] = (uint16_t)((prod[i] - prod[i + n]) & (PARAM_Q - 1));

  memset(eva, 0, sizeof(eva));
  memset(evb, 0, sizeof(evb));
  memset(pe, 0, sizeof(pe));
  memset(prod, 0, sizeof(prod));
}

/* ================================================================
 * Pointwise multiply тА?aliased to convolution (no NTT domain)
 * ================================================================ */

void poly_pointwise(poly *r, const poly *a, const poly *b)
{
  poly_convolution(r, a, b);
}

/* ================================================================
 * Addition: r = a + b mod q
 * ================================================================ */

void poly_add(poly *r, const poly *a, const poly *b)
{
  int i;
  for(i = 0; i < PARAM_N; i++)
    r->coeffs[i] = (uint16_t)(((uint32_t)a->coeffs[i] + (uint32_t)b->coeffs[i]) & (PARAM_Q - 1));
}

/* ================================================================
 * NTT wrappers тА?no-ops (polynomials stay in time domain)
 * ================================================================ */

void poly_ntt(poly *r)
{
  (void)r;
}

void poly_invntt(poly *r)
{
  (void)r;
}
