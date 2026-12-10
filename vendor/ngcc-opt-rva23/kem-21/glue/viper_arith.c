#include "viper_arith.h"
#include <stdint.h>
#include <string.h>

/* MAMBA-Viper's reference toom_cook_4way uses N_SB = VIPER_N/4 = 64, the
 * evaluation order inf, 2, 1, -1, 1/2, -1/2, 0 (the 1/2 points scaled by 8) and
 * the odd inverses 3^-1 = 43691, 9^-1 = 36409, 15^-1 = 61167 modulo 2^16.
 * That is exactly the contract of asm/nike.S, which is byte-identical to the
 * kernel verified for kex-06 MAMBA-NIKE against an exact integer schoolbook and
 * the reference Toom-4.  Here k = 64, so each point product is a single 64x64
 * block and pqf_nike_conv64 applies directly.
 *
 * q divides 2^16, so masks can be deferred until a whole row has been summed.
 * Evaluations of the secret vector are cached across the row.  The overlap
 * fallbacks below are the reference's semantics and must be kept: the cached
 * path reads its inputs after writing out.
 */

_Static_assert(VIPER_N == 256, "Viper Toom kernel requires degree 256");
_Static_assert(VIPER_QLOG <= 13, "Viper projection requires at most 13 bits");

#define N_SB 64
typedef uint16_t evaluation[7][N_SB];

void pqf_nike_eval7(uint16_t *dst, const uint16_t *src, unsigned k);
void pqf_nike_conv64(uint16_t *out, const uint16_t *a, const uint16_t *b);
void pqf_nike_interp7(uint16_t *out, const uint16_t *p, unsigned k);

static void viper_eval(uint16_t *out, const uint16_t *in)
{
    pqf_nike_eval7(out, in, N_SB);
}

static void viper_mask(vpoly out)
{
    for (size_t i = 0; i < VIPER_N; ++i)
        out[i] = (uint16_t)(out[i] & VIPER_Q_MASK);
}

/* out += a*b folded modulo x^VIPER_N + 1, all mod 2^16. */
static void multiply_acc(vpoly out, const evaluation a, const evaluation b)
{
    uint16_t w[7][2 * N_SB];
    uint16_t prod[2 * VIPER_N];
    size_t i, j;

    for (j = 0; j < 7; ++j)
        pqf_nike_conv64(w[j], a[j], b[j]);
    memset(prod, 0, sizeof(prod));
    pqf_nike_interp7(prod, &w[0][0], N_SB);
    for (i = 0; i < VIPER_N; ++i)
        out[i] = (uint16_t)(out[i] + prod[i] - prod[i + VIPER_N]);
}

void poly_mul_basebackend_ref(vpoly out, const vpoly a, const vpoly b)
{
    evaluation ae, be;
    /* The baseline clears out before reading either input, even on overlap. */
    memset(out, 0, sizeof(vpoly));
    viper_eval(&ae[0][0], a);
    viper_eval(&be[0][0], b);
    multiply_acc(out, ae, be);
    viper_mask(out);
}

static int overlaps(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t ap = (uintptr_t)a, bp = (uintptr_t)b;
    return ap <= bp ? bp - ap < an : ap - bp < bn;
}

static void matrix_vector(vpolyvec out, vpoly A[VIPER_K][VIPER_K],
                          const vpolyvec s, int transpose)
{
    size_t i, j, k;
    /* Cached evaluations and deferred masks require disjoint output. */
    if (overlaps(out, sizeof(vpolyvec), A, VIPER_K * sizeof(vpolyvec)) ||
        overlaps(out, sizeof(vpolyvec), s, sizeof(vpolyvec))) {
        vpoly t;
        for (i = 0; i < VIPER_K; ++i) {
            memset(out[i], 0, sizeof(vpoly));
            for (j = 0; j < VIPER_K; ++j) {
                poly_mul_basebackend_ref(t, transpose ? A[j][i] : A[i][j], s[j]);
                for (k = 0; k < VIPER_N; ++k)
                    out[i][k] = (uint16_t)((out[i][k] + t[k]) & VIPER_Q_MASK);
            }
        }
        return;
    }
    {
        evaluation se[VIPER_K], ae;
        for (j = 0; j < VIPER_K; ++j)
            viper_eval(&se[j][0][0], s[j]);
        for (i = 0; i < VIPER_K; ++i) {
            memset(out[i], 0, sizeof(vpoly));
            for (j = 0; j < VIPER_K; ++j) {
                viper_eval(&ae[0][0], transpose ? A[j][i] : A[i][j]);
                multiply_acc(out[i], ae, se[j]);
            }
            /* q divides 2^16: postponing the masks preserves the reference sum. */
            viper_mask(out[i]);
        }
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
    size_t i, k;
    if (overlaps(out, sizeof(vpoly), a, sizeof(vpolyvec)) ||
        overlaps(out, sizeof(vpoly), b, sizeof(vpolyvec))) {
        vpoly t;
        memset(out, 0, sizeof(vpoly));
        for (i = 0; i < VIPER_K; ++i) {
            poly_mul_basebackend_ref(t, a[i], b[i]);
            for (k = 0; k < VIPER_N; ++k)
                out[k] = (uint16_t)((out[k] + t[k]) & VIPER_Q_MASK);
        }
        return;
    }
    {
        evaluation ae, be;
        memset(out, 0, sizeof(vpoly));
        for (i = 0; i < VIPER_K; ++i) {
            viper_eval(&ae[0][0], a[i]);
            viper_eval(&be[0][0], b[i]);
            multiply_acc(out, ae, be);
        }
        viper_mask(out);
    }
}