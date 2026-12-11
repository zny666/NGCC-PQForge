/* Inline the Dilithium reductions into their callers.
 *
 * reduce.h namespaced montgomery_reduce/reduce32/caddq/freeze are out-of-line
 * exported functions. In the SM3-optimised DKEX-512 profile montgomery_reduce
 * alone is 19.6% (plus DKE_montgomery_reduce 2.7%) while ntt/invntt/pointwise
 * themselves are only 18%, i.e. a large part of the cost is the call.
 *
 * Including reduce.h here first means its guard suppresses redefinition when the
 * reference .c is spliced in below, so these macros stay in force for the whole
 * translation unit. Bodies are the reference's expression for expression.
 */
#ifndef PQF_DKEX_REDUCE_INLINE_H
#define PQF_DKEX_REDUCE_INLINE_H

#include "dilithium/params.h"
#include "dilithium/reduce.h"

static inline int32_t pqf_dkex_montgomery_reduce(int64_t a)
{
    int32_t t;
    t = (int64_t)(int32_t)a * QINV;
    t = (a - (int64_t)t * Q) >> 32;
    return t;
}

static inline int32_t pqf_dkex_reduce32(int32_t a)
{
    int32_t t;
    t = (a + (1 << 22)) >> 23;
    t = a - t * Q;
    return t;
}

static inline int32_t pqf_dkex_caddq(int32_t a)
{
    a += (a >> 31) & Q;
    return a;
}

static inline int32_t pqf_dkex_freeze(int32_t a)
{
    a = pqf_dkex_reduce32(a);
    a = pqf_dkex_caddq(a);
    return a;
}

#undef montgomery_reduce
#undef reduce32
#undef caddq
#undef freeze
#define montgomery_reduce pqf_dkex_montgomery_reduce
#define reduce32 pqf_dkex_reduce32
#define caddq pqf_dkex_caddq
#define freeze pqf_dkex_freeze

#endif
