#include <stdint.h>
#include <string.h>
#include "params.h"
#include "poly.h"

void pqf_atlas_schoolbook32(const uint32_t *, const uint32_t *, uint32_t *);
void pqf_atlas_schoolbook64(const uint64_t *, const uint64_t *, uint64_t *);
/* Assembly kernels require disjoint inputs/output; pol_mul stages its result.
 * The retained baseline helpers keep their original overlap read order. */
void pqf_atlas_evaluate32(const uint32_t *, uint32_t *const *, unsigned long);
void pqf_atlas_interpolate32(const uint32_t *const *, uint32_t *,
                             unsigned long, unsigned long);
void pqf_atlas_evaluate64(const uint64_t *, uint64_t *const *, unsigned long);
void pqf_atlas_interpolate64(const uint64_t *const *, uint64_t *,
                             unsigned long, unsigned long);

#define pol_mul pqf_atlas_reference_pol_mul
#if PQF_ATLAS_MODE == 128
#include "poly128.inc"
#elif PQF_ATLAS_MODE == 192
#include "poly192.inc"
#elif PQF_ATLAS_MODE == 256
#include "poly256.inc"
#elif PQF_ATLAS_MODE == 512
#include "poly512.inc"
#else
#error Unsupported registered MORNING-ATLAS parameter
#endif
#undef pol_mul

static void karatsuba16(const uint32_t *a, const uint32_t *b, uint32_t *out)
{
    uint32_t as[8], bs[8], z0[15], z1[15], z2[15];
    for (unsigned i = 0; i < 8; ++i) {
        as[i] = a[i] + a[i + 8];
        bs[i] = b[i] + b[i + 8];
    }
    pqf_atlas_schoolbook32(a, b, z0);
    pqf_atlas_schoolbook32(as, bs, z1);
    pqf_atlas_schoolbook32(a + 8, b + 8, z2);
    memset(out, 0, 31 * sizeof(*out));
    for (unsigned i = 0; i < 15; ++i) {
        out[i] += z0[i];
        out[i + 8] += z1[i] - z0[i] - z2[i];
        out[i + 16] += z2[i];
    }
}

/* Same Toom tree and wrapping divisions as the submission, with assembly
 * evaluation, interpolation and leaves. Not an ordinary convolution swap. */
void pqf_atlas_toom32(const uint32_t *a, const uint32_t *b, uint32_t *out,
                      unsigned long count)
{
    if (count == 8) {
        pqf_atlas_schoolbook32(a, b, out);
        return;
    }
    if (count == 16) {
        karatsuba16(a, b, out);
        return;
    }
    unsigned block = count / 4, products = 2 * block - 1;
    uint32_t av[7][block], bv[7][block], wv[7][products];
    uint32_t *ap[7], *bp[7];
    const uint32_t *wp[7];
    for (unsigned k = 0; k < 7; ++k) {
        ap[k] = av[k];
        bp[k] = bv[k];
        wp[k] = wv[k];
    }
    pqf_atlas_evaluate32(a, ap, block);
    pqf_atlas_evaluate32(b, bp, block);
    for (unsigned k = 0; k < 7; ++k)
        pqf_atlas_toom32(ap[k], bp[k], wv[k], block);
    memset(out, 0, (2 * count - 1) * sizeof(*out));
    pqf_atlas_interpolate32(wp, out, products, block);
}

void pqf_atlas_toom64(const uint64_t *a, const uint64_t *b, uint64_t *out,
                      unsigned long count)
{
    if (count == 8) {
        pqf_atlas_schoolbook64(a, b, out);
        return;
    }
    unsigned block = count / 4, products = 2 * block - 1;
    uint64_t av[7][block], bv[7][block], wv[7][products];
    uint64_t *ap[7], *bp[7];
    const uint64_t *wp[7];
    for (unsigned k = 0; k < 7; ++k) {
        ap[k] = av[k];
        bp[k] = bv[k];
        wp[k] = wv[k];
    }
    pqf_atlas_evaluate64(a, ap, block);
    pqf_atlas_evaluate64(b, bp, block);
    for (unsigned k = 0; k < 7; ++k)
        pqf_atlas_toom64(ap[k], bp[k], wv[k], block);
    memset(out, 0, (2 * count - 1) * sizeof(*out));
    pqf_atlas_interpolate64(wp, out, products, block);
}

void pol_mul(poly *c, const poly *a, const poly *b)
{
#if PQF_ATLAS_MODE == 512
    uint64_t ai[N], bi[N], tmp[2 * N] = {0};
    for (unsigned i = 0; i < N; ++i) {
        ai[i] = a->coeffs[i] & (Q - 1);
        bi[i] = b->coeffs[i] & (Q - 1);
    }
    pqf_atlas_toom64(ai, bi, tmp, N);
    /* The last coefficient is only truncated to uint32_t in the baseline. */
    for (unsigned i = 0; i < N - 1; ++i)
        c->coeffs[i] = (tmp[i] + Q - tmp[i + N]) & (Q - 1);
    c->coeffs[N - 1] = tmp[N - 1];
#else
    uint32_t tmp[2 * N] = {0};
    pqf_atlas_toom32(a->coeffs, b->coeffs, tmp, N);
    for (unsigned i = 0; i < N; ++i)
        c->coeffs[i] = (tmp[i] + Q - tmp[i + N]) & (Q - 1);
#endif
}
