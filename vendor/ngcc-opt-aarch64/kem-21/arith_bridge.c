#include "viper_arith.h"
#include <stdint.h>
#include <string.h>

_Static_assert(VIPER_N == 256, "Viper assembly requires degree 256");
_Static_assert(VIPER_QLOG <= 13, "Viper projection requires at most 13 bits");

typedef uint16_t evaluation[7][64];
void pqf_viper_eval(uint16_t *out, const uint16_t *in);
void pqf_viper_conv64(uint16_t *out, const uint16_t *a, const uint16_t *b);
void pqf_viper_interpolate_acc(uint16_t *out, const uint16_t *evaluations);
void pqf_viper_mask(uint16_t *out, unsigned mask);

/* The assembly keeps the reference's integer promotions, assignment
 * truncations and shifts.  Interpolation and the negacyclic reduction are
 * fused: the 512-halfword product is never materialised, and the final
 * mask is applied once after all products of a row have been added.
 */
static void multiply_acc(vpoly out, const evaluation a, const evaluation b)
{
    uint16_t w[7][128];
    for (size_t j = 0; j < 7; ++j)
        pqf_viper_conv64(w[j], a[j], b[j]);
    pqf_viper_interpolate_acc(out, &w[0][0]);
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
