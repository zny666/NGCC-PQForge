/* Inline the reference reductions into their callers.
 *
 * reduce.h namespaced montgomery_reduce/barrett_reduce are out-of-line exported
 * functions, so every fqmul in the NTT and every coefficient reduction in poly.c
 * pays a call. In the profile of the SM3-optimised build they are 15.5% + 8.6%
 * of the flow while ntt/basemul/invntt themselves are only 8%.
 *
 * Including reduce.h here first means its include guard suppresses the
 * redefinition when the reference .c is spliced in below, so the macros below
 * stay in force for the whole translation unit. The bodies are the reference's
 * expression-for-expression, including the int16_t truncations.
 */
#ifndef PQF_COMPASS_REDUCE_INLINE_H
#define PQF_COMPASS_REDUCE_INLINE_H

#include "params.h"
#include "reduce.h"

static inline int16_t pqf_compass_montgomery_reduce(int32_t a)
{
    int16_t t;
    t = (int16_t)a * QINV;
    t = (a - (int32_t)t * COMPASS_KEM_Q) >> 16;
    return t;
}

static inline int16_t pqf_compass_barrett_reduce(int16_t a)
{
    int16_t t;
    const int16_t v = ((1 << 26) + (COMPASS_KEM_Q >> 1)) / COMPASS_KEM_Q;
    t = ((int32_t)v * a + (1 << 25)) >> 26;
    t *= COMPASS_KEM_Q;
    return a - t;
}

#undef montgomery_reduce
#undef barrett_reduce
#define montgomery_reduce pqf_compass_montgomery_reduce
#define barrett_reduce pqf_compass_barrett_reduce

#endif
