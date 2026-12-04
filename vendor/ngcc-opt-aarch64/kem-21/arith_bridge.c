#include "viper_arith.h"
#include <stdint.h>
#include <string.h>

_Static_assert(VIPER_N == 256, "Viper assembly requires degree 256");
_Static_assert(VIPER_QLOG <= 13, "Viper projection requires at most 13 bits");

typedef uint16_t evaluation[7][64];
void pqf_viper_eval(uint16_t *out, const uint16_t *in);
void pqf_viper_conv64(uint16_t *out, const uint16_t *a, const uint16_t *b);
void pqf_viper_interpolate(uint16_t *product, const uint16_t *evaluations);
void pqf_viper_reduce_acc(uint16_t *out, const uint16_t *product);
void pqf_viper_mask(uint16_t *out, unsigned mask);

/* Keep the reference's integer promotions, assignment truncations and shifts.
 * In particular, do not replace the promoted signed (r3-r2)>>1 with a
 * halfword logical shift, or truncate the inverse products before shifting.
 */
static void multiply_acc(vpoly out, const evaluation a, const evaluation b)
{
    uint16_t w[7][128];
    uint16_t c[512] = {0};
    for (size_t j = 0; j < 7; ++j)
        pqf_viper_conv64(w[j], a[j], b[j]);
#ifdef PQF_VIPER_SCALAR_INTERPOLATION
    const uint16_t inv3 = 43691, inv9 = 36409, inv15 = 61167;
    for (size_t i = 0; i < 127; ++i) {
        uint16_t r0 = w[0][i], r1 = w[1][i], r2 = w[2][i];
        uint16_t r3 = w[3][i], r4 = w[4][i], r5 = w[5][i];
        uint16_t r6 = w[6][i];
        r1 = r1 + r4;
        r5 = r5 - r4;
        r3 = ((r3 - r2) >> 1);
        r4 = r4 - r0;
        r4 = r4 - (r6 << 6);
        r4 = (r4 << 1) + r5;
        r2 = r2 + r3;
        r1 = r1 - (r2 << 6) - r2;
        r2 = r2 - r6;
        r2 = r2 - r0;
        r1 = r1 + 45 * r2;
        r4 = (uint16_t)(((r4 - (r2 << 3)) * (uint32_t)inv3) >> 3);
        r5 = r5 + r1;
        r1 = (uint16_t)(((r1 + (r3 << 4)) * (uint32_t)inv9) >> 1);
        r3 = -(r3 + r1);
        r5 = (uint16_t)(((30 * r1 - r5) * (uint32_t)inv15) >> 2);
        r2 = r2 - r4;
        r1 = r1 - r5;
        c[i] += r6;
        c[i + 64] += r5;
        c[i + 128] += r4;
        c[i + 192] += r3;
        c[i + 256] += r2;
        c[i + 320] += r1;
        c[i + 384] += r0;
    }
#else
    pqf_viper_interpolate(c, &w[0][0]);
#endif
    pqf_viper_reduce_acc(out, c);
}

void poly_mul_basebackend_ref(vpoly out, const vpoly a, const vpoly b)
{
    evaluation ae, be;
    /* The baseline clears out before reading either input, even on overlap. */
    memset(out, 0, sizeof(vpoly));
    pqf_viper_eval(&ae[0][0], a);
    pqf_viper_eval(&be[0][0], b);
    multiply_acc(out, ae, be);
    pqf_viper_mask(out, VIPER_Q_MASK);
}

static int overlaps(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t ap = (uintptr_t)a, bp = (uintptr_t)b;
    return ap <= bp ? bp - ap < an : ap - bp < bn;
}

static void matrix_vector(vpolyvec out, vpoly A[VIPER_K][VIPER_K],
                          const vpolyvec s, int transpose)
{
    /* Cached evaluations and deferred masks require disjoint output. */
    if (overlaps(out, sizeof(vpolyvec), A, VIPER_K * sizeof(vpolyvec)) ||
        overlaps(out, sizeof(vpolyvec), s, sizeof(vpolyvec))) {
        vpoly t;
        for (size_t i = 0; i < VIPER_K; ++i) {
            memset(out[i], 0, sizeof(vpoly));
            for (size_t j = 0; j < VIPER_K; ++j) {
                poly_mul_basebackend_ref(t, transpose ? A[j][i] : A[i][j], s[j]);
                for (size_t k = 0; k < VIPER_N; ++k)
                    out[i][k] = (uint16_t)((out[i][k] + t[k]) & VIPER_Q_MASK);
            }
        }
        return;
    }
    evaluation se[VIPER_K], ae;
    for (size_t j = 0; j < VIPER_K; ++j)
        pqf_viper_eval(&se[j][0][0], s[j]);
    for (size_t i = 0; i < VIPER_K; ++i) {
        memset(out[i], 0, sizeof(vpoly));
        for (size_t j = 0; j < VIPER_K; ++j) {
            pqf_viper_eval(&ae[0][0], transpose ? A[j][i] : A[i][j]);
            multiply_acc(out[i], ae, se[j]);
        }
        /* q divides 2^16: postponing the masks preserves the reference sum. */
        pqf_viper_mask(out[i], VIPER_Q_MASK);
    }
}

void matvec_basebackend_ref(vpolyvec out, vpoly A[VIPER_K][VIPER_K],
                            const vpolyvec s)
{
    matrix_vector(out, A, s, 0);
}

void matTvec_basebackend_ref(vpolyvec out, vpoly A[VIPER_K][VIPER_K],
                             const vpolyvec s)
{
    matrix_vector(out, A, s, 1);
}

void dot_basebackend_ref(vpoly out, const vpolyvec a, const vpolyvec b)
{
    if (overlaps(out, sizeof(vpoly), a, sizeof(vpolyvec)) ||
        overlaps(out, sizeof(vpoly), b, sizeof(vpolyvec))) {
        vpoly t;
        memset(out, 0, sizeof(vpoly));
        for (size_t i = 0; i < VIPER_K; ++i) {
            poly_mul_basebackend_ref(t, a[i], b[i]);
            for (size_t k = 0; k < VIPER_N; ++k)
                out[k] = (uint16_t)((out[k] + t[k]) & VIPER_Q_MASK);
        }
        return;
    }
    evaluation ae, be;
    memset(out, 0, sizeof(vpoly));
    for (size_t i = 0; i < VIPER_K; ++i) {
        pqf_viper_eval(&ae[0][0], a[i]);
        pqf_viper_eval(&be[0][0], b[i]);
        multiply_acc(out, ae, be);
    }
    pqf_viper_mask(out, VIPER_Q_MASK);
}
