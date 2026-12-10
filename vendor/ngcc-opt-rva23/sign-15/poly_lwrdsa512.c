#include <stdint.h>
#include <riscv_vector.h>
#include<string.h>
#include "params.h"
#include "poly.h"
#include<stdlib.h>
#include<stdio.h>
#include<immintrin.h>
#include "auxfunc.h"

#define OVERFLOWING_MUL(X, Y) ((int64_t)((int64_t)(X) * (int64_t)(Y)))


/* ---- RVV Toom-Cook-4 over uint64, three nested levels ---- */

#define PQF_INV3  2863311531ULL
#define PQF_INV9  954437177ULL
#define PQF_INV15 4008636143ULL

/* 8x8 -> 15, mod 2^64.  b stays in one e64m2 vector for the whole loop. */
static void schoolbook_8(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    size_t vl = __riscv_vsetvl_e64m2(N8);
    vuint64m2_t bv = __riscv_vle64_v_u64m2(b, vl);
    memset(res, 0, (2 * N8 - 1) * sizeof(uint64_t));
    for (int i = 0; i < N8; i++) {
        vuint64m2_t r = __riscv_vle64_v_u64m2(res + i, vl);
        r = __riscv_vadd_vv_u64m2(r, __riscv_vmul_vx_u64m2(bv, a[i], vl), vl);
        __riscv_vse64_v_u64m2(res + i, r, vl);
    }
}

typedef void (*pqf_submul)(const uint64_t *, const uint64_t *, uint64_t *);

/* One Toom-Cook-4 layer: 4*SB inputs, 8*SB-1 outputs.  Evaluation order is the
 * reference's aw1..aw7 = inf, 2, 1, -1, 1/2, -1/2, 0 (the 1/2 points scaled by
 * 8).  Interpolation is the reference's uint64 sequence verbatim. */
static void pqf_toom4(const uint64_t *a, const uint64_t *b, uint64_t *res,
                      int SB, pqf_submul sub)
{
    uint64_t aw[7][128], bw[7][128];
    uint64_t w[7][256];
    int j, m, off;
    size_t vl;

    memset(res, 0, (size_t)(8 * SB - 1) * sizeof(uint64_t));

    for (m = 0; m < 2; m++) {
        const uint64_t *src = m ? b : a;
        uint64_t (*dst)[128] = m ? bw : aw;
        off = 0;
        while (off < SB) {
            vl = __riscv_vsetvl_e64m4((size_t)(SB - off));
            vuint64m4_t r0 = __riscv_vle64_v_u64m4(src + off, vl);
            vuint64m4_t r1 = __riscv_vle64_v_u64m4(src + SB + off, vl);
            vuint64m4_t r2 = __riscv_vle64_v_u64m4(src + 2 * SB + off, vl);
            vuint64m4_t r3 = __riscv_vle64_v_u64m4(src + 3 * SB + off, vl);
            vuint64m4_t t0 = __riscv_vadd_vv_u64m4(r0, r2, vl);
            vuint64m4_t t1 = __riscv_vadd_vv_u64m4(r1, r3, vl);
            __riscv_vse64_v_u64m4(dst[2] + off, __riscv_vadd_vv_u64m4(t0, t1, vl), vl);
            __riscv_vse64_v_u64m4(dst[3] + off, __riscv_vsub_vv_u64m4(t0, t1, vl), vl);
            t0 = __riscv_vsll_vx_u64m4(
                     __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r0, 2, vl), r2, vl), 1, vl);
            t1 = __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r1, 2, vl), r3, vl);
            __riscv_vse64_v_u64m4(dst[4] + off, __riscv_vadd_vv_u64m4(t0, t1, vl), vl);
            __riscv_vse64_v_u64m4(dst[5] + off, __riscv_vsub_vv_u64m4(t0, t1, vl), vl);
            t0 = __riscv_vadd_vv_u64m4(
                     __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r3, 3, vl),
                                           __riscv_vsll_vx_u64m4(r2, 2, vl), vl),
                     __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r1, 1, vl), r0, vl), vl);
            __riscv_vse64_v_u64m4(dst[1] + off, t0, vl);
            __riscv_vse64_v_u64m4(dst[6] + off, r0, vl);
            __riscv_vse64_v_u64m4(dst[0] + off, r3, vl);
            off += (int)vl;
        }
    }

    for (j = 0; j < 7; j++)
        sub(aw[j], bw[j], w[j]);

    off = 0;
    while (off < 2 * SB - 1) {
        vl = __riscv_vsetvl_e64m2((size_t)(2 * SB - 1 - off));
        vuint64m2_t r0 = __riscv_vle64_v_u64m2(w[0] + off, vl);
        vuint64m2_t r1 = __riscv_vle64_v_u64m2(w[1] + off, vl);
        vuint64m2_t r2 = __riscv_vle64_v_u64m2(w[2] + off, vl);
        vuint64m2_t r3 = __riscv_vle64_v_u64m2(w[3] + off, vl);
        vuint64m2_t r4 = __riscv_vle64_v_u64m2(w[4] + off, vl);
        vuint64m2_t r5 = __riscv_vle64_v_u64m2(w[5] + off, vl);
        vuint64m2_t r6 = __riscv_vle64_v_u64m2(w[6] + off, vl);
        vuint64m2_t t;

        r1 = __riscv_vadd_vv_u64m2(r1, r4, vl);
        r5 = __riscv_vsub_vv_u64m2(r5, r4, vl);
        r3 = __riscv_vsrl_vx_u64m2(__riscv_vsub_vv_u64m2(r3, r2, vl), 1, vl);
        t = __riscv_vsll_vx_u64m2(r6, 6, vl);
        r4 = __riscv_vsub_vv_u64m2(__riscv_vsub_vv_u64m2(r4, r0, vl), t, vl);
        r4 = __riscv_vadd_vv_u64m2(__riscv_vsll_vx_u64m2(r4, 1, vl), r5, vl);
        r2 = __riscv_vadd_vv_u64m2(r2, r3, vl);
        t = __riscv_vsll_vx_u64m2(r2, 6, vl);
        r1 = __riscv_vsub_vv_u64m2(__riscv_vsub_vv_u64m2(r1, t, vl), r2, vl);
        r2 = __riscv_vsub_vv_u64m2(__riscv_vsub_vv_u64m2(r2, r6, vl), r0, vl);
        r1 = __riscv_vadd_vv_u64m2(r1, __riscv_vmul_vx_u64m2(r2, 45, vl), vl);
        t = __riscv_vsll_vx_u64m2(r2, 3, vl);
        r4 = __riscv_vsub_vv_u64m2(r4, t, vl);
        r4 = __riscv_vsrl_vx_u64m2(__riscv_vmul_vx_u64m2(r4, PQF_INV3, vl), 3, vl);
        r5 = __riscv_vadd_vv_u64m2(r5, r1, vl);
        t = __riscv_vsll_vx_u64m2(r3, 4, vl);
        r1 = __riscv_vadd_vv_u64m2(r1, t, vl);
        r1 = __riscv_vsrl_vx_u64m2(__riscv_vmul_vx_u64m2(r1, PQF_INV9, vl), 1, vl);
        r3 = __riscv_vrsub_vx_u64m2(__riscv_vadd_vv_u64m2(r3, r1, vl), 0, vl);
        t = __riscv_vsub_vv_u64m2(__riscv_vmul_vx_u64m2(r1, 30, vl), r5, vl);
        r5 = __riscv_vsrl_vx_u64m2(__riscv_vmul_vx_u64m2(t, PQF_INV15, vl), 2, vl);
        r2 = __riscv_vsub_vv_u64m2(r2, r4, vl);
        r1 = __riscv_vsub_vv_u64m2(r1, r5, vl);

        __riscv_vse64_v_u64m2(res + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + off, vl), r6, vl), vl);
        __riscv_vse64_v_u64m2(res + SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + SB + off, vl), r5, vl), vl);
        __riscv_vse64_v_u64m2(res + 2*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 2*SB + off, vl), r4, vl), vl);
        __riscv_vse64_v_u64m2(res + 3*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 3*SB + off, vl), r3, vl), vl);
        __riscv_vse64_v_u64m2(res + 4*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 4*SB + off, vl), r2, vl), vl);
        __riscv_vse64_v_u64m2(res + 5*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 5*SB + off, vl), r1, vl), vl);
        __riscv_vse64_v_u64m2(res + 6*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 6*SB + off, vl), r0, vl), vl);
        off += (int)vl;
    }
}

static void toom4_32(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    pqf_toom4(a, b, res, N8, schoolbook_8);
}

static void toom4_128(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    pqf_toom4(a, b, res, N32, toom4_32);
}

static void toom_cook_4way(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    pqf_toom4(a, b, res, N128, toom4_128);
}

void pol_mul(poly *c, const poly *a, const poly *b) {
  unsigned int i;
  uint64_t r[2*N];
  uint64_t ai[N];
  uint64_t bi[N];

  for(i = 0; i < N; i++) {
    ai[i] = (uint64_t)a->coeffs[i] & (Q - 1);
    bi[i] = (uint64_t)b->coeffs[i] & (Q - 1);
  }

  for(i = 0; i < 2*N; i++)
    r[i] = 0;

  toom_cook_4way(ai, bi, r);

  for(i = N; i < 2*N-1; i++) {
    r[i-N] = (r[i-N] + Q - r[i]) & (Q - 1);
  }

  for(i = 0; i < N; i++)
    c->coeffs[i] = r[i];
}

void poly_freeze(poly *a, int mod) {
  unsigned int i;

  for(i = 0; i < N; ++i)
    a->coeffs[i] = a->coeffs[i] & (mod - 1);
}

/*************************************************
* Name:        poly_add
*
* Description: Add polynomials. No modular reduction is performed.
*
* Arguments:   - poly *c: pointer to output polynomial
*              - poly *a: pointer to first summand
*              - poly *b: pointer to second summand
**************************************************/
void poly_add(poly *c, const poly *a, const poly *b)  {
  unsigned int i;

  for(i = 0; i < N; ++i)
    c->coeffs[i] = (a->coeffs[i] + b->coeffs[i]);
}

/*************************************************
* Name:        poly_sub
*
* Description: Subtract polynomials. Assumes coefficients of input polynomials
*              to be less than 2*Q. No modular reduction is performed.
*
* Arguments:   - poly *c: pointer to output polynomial
*              - poly *a: pointer to first input polynomial
*              - poly *b: pointer to second input polynomial to be subtraced
*                         from first input polynomial
**************************************************/
void poly_sub(poly *c, const poly *a, const poly *b) {
  unsigned int i;

  for(i = 0; i < N; ++i)
    c->coeffs[i] = a->coeffs[i] + 2*Q - b->coeffs[i];
}

/*************************************************
* Name:        poly_neg
*
* Description: Negate polynomial in-place.
*              Assumes input coefficients to be less than 2*Q (P).
*
* Arguments:   - poly *a: pointer to input/output polynomial
**************************************************/
void poly_neg(poly *a) {
  unsigned int i;

  for(i = 0; i < N; ++i)
    a->coeffs[i] = 2*Q - a->coeffs[i];
}

/*************************************************
* Name:        poly_shiftl
*
* Description: Multiply polynomial by 2^k, in-place
*
* Arguments:   - poly *a: pointer to input/output polynomial
*              - unsigned int k: exponent
**************************************************/
void poly_shiftl(poly *a, unsigned int k) {
  unsigned int i;

  for(i = 0; i < N; ++i)
    a->coeffs[i] <<= k;
}

/*************************************************
* Name:        poly_chknorm
*
* Description: Check infinity norm of polynomial against given bound.
*              Assumes input coefficients to be standard representatives.
*
* Arguments:   - const poly *a: pointer to polynomial
*              - uint32_t B: norm bound
*
* Returns 0 if norm is strictly smaller than B and 1 otherwise.
**************************************************/
int poly_chknorm(const poly *a, uint32_t B, int mod) {
  unsigned int i;
  int32_t t;

  /* It is ok to leak which coefficient violates the bound since
     the probability for each coefficient is independent of secret
     data but we must not leak the sign of the centralized representative. */
  for(i = 0; i < N; ++i) {
    /* Absolute value of centralized representative */
    t = mod/2 - a->coeffs[i];
    t ^= (t >> 31);
    t = mod/2 - t;
    t = t & (mod-1);

    if((uint32_t)t >= B) {
      return 1;
    }
  }

  return 0;
}

/*************************************************
* Name:        poly_uniform
*
* Description: Sample uniformly random polynomial using stream of random bytes.
*              Assumes that enough random bytes are given (e.g.
*              5*SHAKE128_RATE bytes).
*
* Arguments:   - poly *a: pointer to output polynomial
*              - unsigned char *buf: array of random bytes
**************************************************/
void poly_uniform(poly *a, unsigned char *buf) {
  unsigned int ctr, pos;
  uint32_t t;

  ctr = pos = 0;
  while(ctr < N) {
    t  = buf[pos++];
    t |= (uint32_t)buf[pos++] << 8;
    t |= (uint32_t)buf[pos++] << 16;
    t &= 0x7FFFFF;

    if(t < Q)
      a->coeffs[ctr++] = t;
  }
}

/*************************************************
* Name:        rej_eta
*
* Description: Sample uniformly random coefficients in [-ETA, ETA] by
*              performing rejection sampling using array of random bytes
*
* Arguments:   - uint32_t *a: pointer to output array (allocated)
*              - unsigned int len: number of coefficients to be sampled
*              - const unsigned char *buf: array of random bytes
*              - unsigned int buflen: length of array of random bytes
*
* Returns number of sampled coefficients. Can be smaller than len if not enough
* random bytes were given.
**************************************************/
static unsigned int rej_eta(uint32_t *a,
                            unsigned int len,
                            const unsigned char *buf,
                            unsigned int buflen)
{
//#if ETA > 7
//#error "rej_eta() assumes ETA <= 7"
//#endif
  unsigned int ctr, pos;
  unsigned char t0, t1;

  ctr = pos = 0;
  while(ctr < len) {
#if ETA <= 3
    t0 = buf[pos] & 0x07;
    t1 = buf[pos++] >> 5;
#else
    t0 = buf[pos] & 0x0F;
    t1 = buf[pos++] >> 4;
#endif

    if(t0 <= 2*ETA)
      a[ctr++] = Q + ETA - t0;
    if(t1 <= 2*ETA && ctr < N)
      a[ctr++] = Q + ETA - t1;

    if(pos >= buflen)
      break;
  }

  return ctr;
}

/*************************************************
* Name:        poly_uniform_eta
*
* Description: Sample polynomial with uniformly random coefficients
*              in [-ETA,ETA] by performing rejection sampling using the
*              output stream from SHAKE256(seed|nonce)
*
* Arguments:   - poly *a: pointer to output polynomial
*              - const unsigned char seed[]: byte array with seed of length
*                                            SEEDBYTES
*              - unsigned char nonce: nonce byte
**************************************************/
void poly_uniform_eta(poly *a,
                      const unsigned char seed[SEEDBYTES],
                      unsigned char nonce)
{
  unsigned int i, ctr = 0;
  unsigned char inbuf[SEEDBYTES + 2];
  /* Probability that we need more than 2 blocks: < 2^{-84} */
  unsigned char outbuf[XOF_136];
  unsigned char counter = 0;
  unsigned int pos = 0;

  for(i= 0; i < SEEDBYTES; ++i)
    inbuf[i] = seed[i];
  inbuf[SEEDBYTES] = nonce;

  while(ctr < N) {
    /* Add counter to avoid repeating output */
    inbuf[SEEDBYTES + 1] = counter++;

    /* Generate fresh pseudorandom block */
    pseudoXOF((unsigned long long)(XOF_136 * 8),
        inbuf,
        (SEEDBYTES + 2) * 8,
        outbuf);

    /* Rejection sampling */
    pos = rej_eta(a->coeffs + ctr,
        N - ctr,
        outbuf,
        XOF_136);
    ctr += pos;
  }
}

/*************************************************
* Name:        rej_gamma1m1
*
* Description: Sample uniformly random coefficients
*              in [-(GAMMA1 - 1), GAMMA1 - 1] by performing rejection sampling
*              using array of random bytes
*
* Arguments:   - uint32_t *a: pointer to output array (allocated)
*              - unsigned int len: number of coefficients to be sampled
*              - const unsigned char *buf: array of random bytes
*              - unsigned int buflen: length of array of random bytes
*
* Returns number of sampled coefficients. Can be smaller than len if not enough
* random bytes were given.
**************************************************/
static unsigned int rej_gamma1m1(uint32_t *a,
                                 unsigned int len,
                                 const unsigned char *buf,
                                 unsigned int buflen)
{
#if GAMMA1 <= (1 << 19)
  unsigned int ctr, pos;
  uint32_t t;

  ctr = pos = 0;
  while(ctr < len) {
    t  = buf[pos];
    t |= (uint32_t)buf[pos + 1] << 8;
    t |= (uint32_t)buf[pos + 2] << 16;
    t &= 0xFFFFF;

    t  = buf[pos + 2] >> 4;
    t |= (uint32_t)buf[pos + 3] << 4;
    t |= (uint32_t)buf[pos + 4] << 12;

    pos += 5;

    if(t <= 2*GAMMA1 - 2)
      a[ctr++] = Q + GAMMA1 - 1 - t;
    if(t <= 2*GAMMA1 - 2 && ctr < len)
      a[ctr++] = Q + GAMMA1 - 1 - t;

    if(pos > buflen - 5)
      break;
  }

  return ctr;
#elif GAMMA1 <= (1 << 23)
  unsigned int ctr, pos;
  uint32_t t;

  ctr = pos = 0;
  while (ctr < len) {
    t = buf[pos];
    t |= (uint32_t)buf[pos + 1] << 8;
    t |= (uint32_t)buf[pos + 2] << 16;

    pos += 3;

    if (t <= 2*GAMMA1 - 2)
      a[ctr++] = Q + GAMMA1 - 1 - t;

    if (pos > buflen - 3)
      break;
  }

  return ctr;
#else
#error "rej_gamma1m1() assumes GAMMA1 - 1 fits in 19 bits"
#endif
}

/*************************************************
* Name:        poly_uniform_gamma1m1
*
* Description: Sample polynomial with uniformly random coefficients
*              in [-(GAMMA1 - 1), GAMMA1 - 1] by performing rejection
*              sampling on output stream of SHAKE256(seed|nonce)
*
* Arguments:   - poly *a: pointer to output polynomial
*              - const unsigned char seed[]: byte array with seed of length
*                                            SEEDBYTES + CRHBYTES
*              - uint16_t nonce: 16-bit nonce
**************************************************/
void poly_uniform_gamma1m1(poly *a,
                           const unsigned char seed[SEEDBYTES + CRHBYTES],
                           uint16_t nonce)
{
  unsigned int i, ctr = 0;
  unsigned char inbuf[SEEDBYTES + CRHBYTES + 2];

  /* Conservative buffer size */
#define MAX_BLOCKS 6
#define OUTBUF_SIZE (MAX_BLOCKS * XOF_136)

  unsigned char outbuf[OUTBUF_SIZE];

  /* Prepare static part of input */
  for(i = 0; i < SEEDBYTES + CRHBYTES; ++i)
    inbuf[i] = seed[i];

  while(ctr < N) {
    /* Domain separation using nonce */
    inbuf[SEEDBYTES + CRHBYTES]     = nonce & 0xFF;
    inbuf[SEEDBYTES + CRHBYTES + 1] = nonce >> 8;

    /* Generate pseudorandom bytes */
    if(pseudoXOF(OUTBUF_SIZE * 8,
          inbuf,
          (SEEDBYTES + CRHBYTES + 2) * 8,
          outbuf) != 0) {
      /* Handle error */
      return;
    }

    /* Rejection sampling */
    ctr += rej_gamma1m1(a->coeffs + ctr,
        N - ctr,
        outbuf,
        OUTBUF_SIZE);

    nonce++;  /* Move to next domain */
  }
}

/*************************************************
* Name:        polyeta_pack(Changed)
*
* Description: Bit-pack polynomial with coefficients in [-ETA,ETA].
*              Input coefficients are assumed to be standard representatives.
*
* Arguments:   - unsigned char *r: pointer to output byte array with at least
*                                  POLETA_SIZE_PACKED bytes
*              - const poly *a: pointer to input polynomial
**************************************************/
void polyeta_pack(unsigned char *r, const poly *a) {
  unsigned int i;
  unsigned char t[4];

  for(i = 0; i < N/4; ++i) {
    t[0] = Q + ETA - a->coeffs[4*i+0];
    t[1] = Q + ETA - a->coeffs[4*i+1];
    t[2] = Q + ETA - a->coeffs[4*i+2];
    t[3] = Q + ETA - a->coeffs[4*i+3];


    r[3*i+0] = (t[0] & 0x3F) | ((t[1] & 0x03) << 6);
    r[3*i+1] = ((t[1]>>2) & 0x0F) | ((t[2] & 0x0F) << 4);
    r[3*i+2] = ((t[2]>>4) & 0x03) | ((t[3] & 0x3F) << 2);

  }


}


/*************************************************
* Name:        polyeta_unpack(Changed)
*
* Description: Unpack polynomial with coefficients in [-ETA,ETA].
*              Output coefficients are not standard representatives but
*              no greater than Q + ETA.
*
* Arguments:   - poly *r: pointer to output polynomial
*              - const unsigned char *a: byte array with bit-packed polynomial
**************************************************/
void polyeta_unpack(poly *r, const unsigned char *a) {
  unsigned int i;

  for(i = 0; i < N/4; ++i) {
    r->coeffs[4*i+0] = (a[3*i+0] & 0x3F);
    r->coeffs[4*i+1] = (((a[3*i+0]>>6) & 0x03) | ((a[3*i+1] & 0x0F) << 2));
    r->coeffs[4*i+2] = (((a[3*i+1]>>4) & 0x0F) | ((a[3*i+2] & 0x03) << 4));
    r->coeffs[4*i+3] = ((a[3*i+2]>>2) & 0x3F);

    r->coeffs[4*i+0] = Q + ETA - r->coeffs[4*i+0];
    r->coeffs[4*i+1] = Q + ETA - r->coeffs[4*i+1];
    r->coeffs[4*i+2] = Q + ETA - r->coeffs[4*i+2];
    r->coeffs[4*i+3] = Q + ETA - r->coeffs[4*i+3];
  }
}

/*************************************************
* Name:        polyt1_pack(Checked)
*
* Description: Bit-pack polynomial t1 with coefficients fitting in 9 bits.
*              Input coefficients are assumed to be standard representatives.
*
* Arguments:   - unsigned char *r: pointer to output byte array with at least
*                                  POLT1_SIZE_PACKED bytes
*              - const poly *a: pointer to input polynomial
**************************************************/
void polyt1_pack(unsigned char *r, const poly *a) {
  unsigned int i, j;

  for (i = 0, j = 0; i < N; i += 8, j += 13) {
    r[j] = a->coeffs[i] & 0xff;
    r[j+1] = (a->coeffs[i] >> 8) | ((a->coeffs[i+1] & 0x7) << 5);
    r[j+2] = (a->coeffs[i+1] >> 3) & 0xff;
    r[j+3] = (a->coeffs[i+1] >> 11) | ((a->coeffs[i+2] & 0x3f) << 2);
    r[j+4] = (a->coeffs[i+2] >> 6) | ((a->coeffs[i+3] & 0x1) << 7);
    r[j+5] = (a->coeffs[i+3] >> 1) & 0xff;
    r[j+6] = (a->coeffs[i+3] >> 9) | ((a->coeffs[i+4] & 0xf) << 4);
    r[j+7] = (a->coeffs[i+4] >> 4) & 0xff;
    r[j+8] = (a->coeffs[i+4] >> 12) | ((a->coeffs[i+5] & 0x7f) << 1);
    r[j+9] = (a->coeffs[i+5] >> 7) | ((a->coeffs[i+6] & 0x3) << 6);
    r[j+10] = (a->coeffs[i+6] >> 2) & 0xff;
    r[j+11] = (a->coeffs[i+6] >> 10) | ((a->coeffs[i+7] & 0x1f) << 3);
    r[j+12] = a->coeffs[i+7] >> 5;
  }
}

/*************************************************
* Name:        polyt1_unpack(Checked)
*
* Description: Unpack polynomial t1 with 9-bit coefficients.
*              Output coefficients are not standard representatives.
*
* Arguments:   - poly *r: pointer to output polynomial
*              - const unsigned char *a: byte array with bit-packed polynomial
**************************************************/
void polyt1_unpack(poly *r, const unsigned char *a) {
  unsigned int i, j;

  for (i = 0, j = 0; i < N; i += 8, j += 13) {
    r->coeffs[i] = a[j] | ((uint32_t)(a[j+1] & 0x1f) << 8);
    r->coeffs[i+1] = (a[j+1] >> 5) | ((uint32_t)a[j+2] << 3) | ((uint32_t)(a[j+3] & 0x3) << 11);
    r->coeffs[i+2] = (a[j+3] >> 2) | ((uint32_t)(a[j+4] & 0x7f) << 6);
    r->coeffs[i+3] = (a[j+4] >> 7) | ((uint32_t)a[j+5] << 1) | ((uint32_t)(a[j+6] & 0xf) << 9);
    r->coeffs[i+4] = (a[j+6] >> 4) | ((uint32_t)a[j+7] << 4) | ((uint32_t)(a[j+8] & 0x1) << 12);
    r->coeffs[i+5] = (a[j+8] >> 1) | ((uint32_t)(a[j+9] & 0x3f) << 7);
    r->coeffs[i+6] = (a[j+9] >> 6) | ((uint32_t)a[j+10] << 2) | ((uint32_t)(a[j+11] & 0x7) << 10);
    r->coeffs[i+7] = (a[j+11] >> 3) | ((uint32_t)a[j+12] << 5);
  }
}

/*************************************************
* Name:        polyt0_pack(Changed)
*
* Description: Bit-pack polynomial t0 with coefficients in ]-2^{D/2}, 2^{D/2}].
*              Input coefficients are assumed to be standard representatives.
*
* Arguments:   - unsigned char *r: pointer to output byte array with at least
*                                  POLT0_SIZE_PACKED bytes
*              - const poly *a: pointer to input polynomial
**************************************************/
/*Range of t_0--> -2^9 to 2^9 --> 10bits

Inputs:  8 * 10(bits)
Outputs: 10 * 8(1 Byte)
*/
void polyt0_pack(unsigned char *r, const poly *a) {
  unsigned int i;
  uint32_t t[8];

  for(i = 0; i < N/8; ++i) {
    t[0] = Q + (1 << (D-1)) - a->coeffs[8*i+0];
    t[1] = Q + (1 << (D-1)) - a->coeffs[8*i+1];
    t[2] = Q + (1 << (D-1)) - a->coeffs[8*i+2];
    t[3] = Q + (1 << (D-1)) - a->coeffs[8*i+3];
    t[4] = Q + (1 << (D-1)) - a->coeffs[8*i+4];
    t[5] = Q + (1 << (D-1)) - a->coeffs[8*i+5];
    t[6] = Q + (1 << (D-1)) - a->coeffs[8*i+6];
    t[7] = Q + (1 << (D-1)) - a->coeffs[8*i+7];

    r[10*i+0] = (t[0] & 0xFF);
    r[10*i+1] = ((t[0] & 0x300) >> 8)  | ((t[1] & 0x3F)<<2);

    r[10*i+2] = ((t[1] & 0x3C0) >> 6) | ((t[2] & 0x00F) << 4);
    r[10*i+3] = ((t[2]>>4) & 0x3F) | ((t[3] & 0x3)<<6);

    r[10*i+4] = ((t[3] >> 2) & 0xFF) ;
    r[10*i+5] = (t[4] & 0xFF);

    r[10*i+6] = ((t[4] & 0x300) >> 8)  | ((t[5] & 0x03F) << 2);
    r[10*i+7] = ((t[5] & 0x3C0) >> 6) | ((t[6] & 0x00F) << 4);
    r[10*i+8] = (((t[6]>>4) & 0x3F) | ((t[7] & 0x3) << 6));

    r[10*i+9] = ((t[7]>>2)& 0xFF)  ;
  }
}

/*************************************************
* Name:        polyt0_unpack(Changed)
*
* Description: Unpack polynomial t0 with coefficients in ]-2^{D/2}, 2^{D/2}].
*              Output coefficients are not standard representatives but at most
*              Q + 2^{D/2}.
*
* Arguments:   - poly *r: pointer to output polynomial
*              - const unsigned char *a: byte array with bit-packed polynomial
**************************************************/
void polyt0_unpack(poly *r, const unsigned char *a) {
  unsigned int i;

  for(i = 0; i < N/8; ++i) {

    r->coeffs[8*i+0] = ((a[10*i+0]) | ((a[10*i+1] & 0x3) << 8) );
    r->coeffs[8*i+1] = (((a[10*i+1] >>2) & 0x3F) | ((a[10*i+2] & 0x0F) << 6) );

    r->coeffs[8*i+2] = (((a[10*i+2] >> 4) & 0xF) | ((a[10*i+3] & 0x3F) <<4) );

    r->coeffs[8*i+3] = (((a[10*i+3]>>6) & 0x3) | ((a[10*i+4] & 0xFF) <<2));
    r->coeffs[8*i+4] = ((a[10*i+5]) | ((a[10*i+6] & 0x3) << 8));
    r->coeffs[8*i+5] = (((a[10*i+6] >>2) & 0x3F) | ((a[10*i+7] & 0xF) << 6));
    r->coeffs[8*i+6] = (((a[10*i+7] >> 4) & 0xF) | ((a[10*i+8] & 0x3F) <<4) );
    r->coeffs[8*i+7] = (((a[10*i+8]>>6) & 0x3) | ((a[10*i+9] & 0xFF) <<2));

    r->coeffs[8*i+0] = Q + (1 << (D-1)) - r->coeffs[8*i+0];
    r->coeffs[8*i+1] = Q + (1 << (D-1)) - r->coeffs[8*i+1];
    r->coeffs[8*i+2] = Q + (1 << (D-1)) - r->coeffs[8*i+2];
    r->coeffs[8*i+3] = Q + (1 << (D-1)) - r->coeffs[8*i+3];
    r->coeffs[8*i+4] = Q + (1 << (D-1)) - r->coeffs[8*i+4];
    r->coeffs[8*i+5] = Q + (1 << (D-1)) - r->coeffs[8*i+5];
    r->coeffs[8*i+6] = Q + (1 << (D-1)) - r->coeffs[8*i+6];
    r->coeffs[8*i+7] = Q + (1 << (D-1)) - r->coeffs[8*i+7];

  }
}


/*************************************************
* Name:        polyz_pack(Checked)
*
* Description: Bit-pack polynomial z with coefficients
*              in [-(GAMMA1 - 1), GAMMA1 - 1].
*              Input coefficients are assumed to be standard representatives.
*
* Arguments:   - unsigned char *r: pointer to output byte array with at least
*                                  POLZ_SIZE_PACKED bytes
*              - const poly *a: pointer to input polynomial
**************************************************/
void polyz_pack(unsigned char *r, const poly *a) {
#if GAMMA1 <= (1 << 19)
  unsigned int i;
  uint32_t t[2];

  for(i = 0; i < N/2; ++i) {
    /* Map to {0,...,2*GAMMA1 - 2} */
    t[0] = GAMMA1 - 1 - a->coeffs[2*i+0];
    t[0] += ((int32_t)t[0] >> 31) & Q;
    t[1] = GAMMA1 - 1 - a->coeffs[2*i+1];
    t[1] += ((int32_t)t[1] >> 31) & Q;

    r[5*i+0]  = t[0];
    r[5*i+1]  = t[0] >> 8;
    r[5*i+2]  = t[0] >> 16;
    r[5*i+2] |= t[1] << 4;
    r[5*i+3]  = t[1] >> 4;
    r[5*i+4]  = t[1] >> 12;
  }
#elif GAMMA1 <= (1 << 21)
  unsigned int i, j;
  uint32_t t[4];

  for (i = 0, j = 0; i < N; i += 4, j += 11) {
    t[0] = GAMMA1 - 1 - a->coeffs[i];
    t[0] += ((int32_t)t[0] >> 31) & Q;
    t[1] = GAMMA1 - 1 - a->coeffs[i+1];
    t[1] += ((int32_t)t[1] >> 31) & Q;
    t[2] = GAMMA1 - 1 - a->coeffs[i+2];
    t[2] += ((int32_t)t[2] >> 31) & Q;
    t[3] = GAMMA1 - 1 - a->coeffs[i+3];
    t[3] += ((int32_t)t[3] >> 31) & Q;

    r[j] = t[0] & 0xff;
    r[j+1] = (t[0] >> 8) & 0xff;
    r[j+2] = (t[0] >> 16) | ((t[1] & 0x3) << 6);
    r[j+3] = (t[1] >> 2) & 0xff;
    r[j+4] = (t[1] >> 10) & 0xff;
    r[j+5] = (t[1] >> 18) | ((t[2] & 0xf) << 4);
    r[j+6] = (t[2] >> 4) & 0xff;
    r[j+7] = (t[2] >> 12) & 0xff;
    r[j+8] = (t[2] >> 20) | ((t[3] & 0x3f) << 2);
    r[j+9] = (t[3] >> 6) & 0xff;
    r[j+10] = t[3] >> 14;
  }
#else
#error "polyz_pack() assumes GAMMA1 <= 2^{19}"
#endif
}


/*************************************************
* Name:        polyz_unpack(Checked)
*
* Description: Unpack polynomial z with coefficients
*              in [-(GAMMA1 - 1), GAMMA1 - 1].
*              Output coefficients are not standard representatives but at
*              most Q + GAMMA1 - 1.
*
* Arguments:   - poly *r: pointer to output polynomial
*              - const unsigned char *a: byte array with bit-packed polynomial
**************************************************/
void polyz_unpack(poly *r, const unsigned char *a) {
  unsigned int i, j;

  for(i = 0, j = 0; i < N; i += 4, j += 11) {
    r->coeffs[i] = a[j] | ((uint32_t)a[j+1] << 8) | ((uint32_t)(a[j+2] & 0x3f) << 16);
    r->coeffs[i+1] = (a[j+2] >> 6) | ((uint32_t)a[j+3] << 2) | ((uint32_t)a[j+4] << 10) | ((uint32_t)(a[j+5] & 0xf) << 18);
    r->coeffs[i+2] = (a[j+5] >> 4) | ((uint32_t)a[j+6] << 4) | ((uint32_t)a[j+7] << 12) | ((uint32_t)(a[j+8] & 0x3) << 20);
    r->coeffs[i+3] = (a[j+8] >> 2) | ((uint32_t)a[j+9] << 6) | ((uint32_t)a[j+10] << 14);

    r->coeffs[i+0] = GAMMA1 - 1 - r->coeffs[i];
    r->coeffs[i+0] += ((int32_t)r->coeffs[i] >> 31) & Q;
    r->coeffs[i+1] = GAMMA1 - 1 - r->coeffs[i+1];
    r->coeffs[i+1] += ((int32_t)r->coeffs[i+1] >> 31) & Q;
    r->coeffs[i+2] = GAMMA1 - 1 - r->coeffs[i+2];
    r->coeffs[i+2] += ((int32_t)r->coeffs[i+2] >> 31) & Q;
    r->coeffs[i+3] = GAMMA1 - 1 - r->coeffs[i+3];
    r->coeffs[i+3] += ((int32_t)r->coeffs[i+3] >> 31) & Q;
  }
}

/*************************************************
* Name:        polyw1_pack(Checked)
*
* Description: Bit-pack polynomial w1 with coefficients in [0, 15].
*              Input coefficients are assumed to be standard representatives.
*
* Arguments:   - unsigned char *r: pointer to output byte array with at least
*                                  POLW1_SIZE_PACKED bytes
*              - const poly *a: pointer to input polynomial
**************************************************/
void polyw1_pack(unsigned char *r, const poly *a) {
  unsigned int i;

  for(i = 0; i < N/2; ++i)
    r[i] = a->coeffs[2*i+0] | (a->coeffs[2*i+1] << 4);
}
