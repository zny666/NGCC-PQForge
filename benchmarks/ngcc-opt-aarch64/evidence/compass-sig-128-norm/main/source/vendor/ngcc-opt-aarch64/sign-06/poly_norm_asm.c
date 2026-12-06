#include "poly.h"
#include "reduce.h"
#undef poly_pointwise_montgomery
#define poly_pointwise_montgomery pqf_compass_reference_pointwise
#undef poly_uniform
#define poly_uniform pqf_compass_reference_uniform
#undef poly_chknorm
#define poly_chknorm pqf_compass_reference_chknorm
#include "poly_reference.inc"
#undef poly_chknorm
#define poly_chknorm COMPASS_SIG_NAMESPACE(poly_chknorm)
#include "poly_norm_check.inc"
#undef poly_uniform
#define poly_uniform COMPASS_SIG_NAMESPACE(poly_uniform)
#undef poly_pointwise_montgomery
#define poly_pointwise_montgomery COMPASS_SIG_NAMESPACE(poly_pointwise_montgomery)

void pqf_compass_pointwise(int32_t *, const int32_t *, const int32_t *,
                           unsigned long, uint32_t, uint32_t);

void poly_pointwise_montgomery(poly *c, const poly *a, const poly *b)
{
    pqf_compass_pointwise(c->coeffs, a->coeffs, b->coeffs, N, Q, QINV);
}

#include "matrix_stream.h"
void poly_uniform(poly *a,
                  const uint8_t seed[SEEDBYTES],
                  uint16_t nonce)
{
  unsigned int i, ctr, off;
  unsigned int buflen = POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES;
  uint8_t buf[POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES + 2];
  pqf_sig_matrix_stream state;

  pqf_sig_matrix_init(&state, seed, nonce);
  pqf_sig_matrix_squeeze(buf, POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES, &state);

  ctr = rej_uniform(a->coeffs, N, buf, buflen);

  while(ctr < N) {
    off = buflen % 3;
    for(i = 0; i < off; ++i)
      buf[i] = buf[buflen - off + i];

    pqf_sig_matrix_squeeze(buf + off, STREAM128_BLOCKBYTES, &state);
    buflen = STREAM128_BLOCKBYTES + off;
    ctr += rej_uniform(a->coeffs + ctr, N - ctr, buf, buflen);
  }
}
