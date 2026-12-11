/* COMPASS-KEM NTT / inverse NTT on RVV, SEW=16.
 *
 * The reference translation unit is retained verbatim (renamed) so its zetas
 * tables, basemul and every reduction stay the submission's; only ntt/invntt are
 * replaced. Butterflies vectorise over j inside a block, which is contiguous in
 * both halves, with the block's zeta as a scalar operand.
 *
 * Montgomery uses the 16-bit high/low pair instead of widening: with
 * lo = low16(b*zeta), hi = high16(b*zeta), m = low16(lo*QINV), the result is
 * hi - high16(m*q) - (lo < low16(m*q)), which is exactly
 * (b*zeta - m*q) >> 16 with the reference's int16 truncations. Nine vector
 * instructions, no SEW changes inside the butterfly.
 *
 * Barrett widens because the reference computes ((int32)v*a + 2^25) >> 26 and
 * then truncates to int16 before multiplying by q; vnsrl by 0 reproduces that
 * truncation. q=3329 keeps the reference's lazy forward butterflies and its
 * inverse sum-only reduction, q=7681 reduces both, exactly as the reference's
 * two #if branches do.
 */
#include "reduce_inline.h"
/* ntt.h maps ntt/invntt/zetas/basemul through COMPASS_KEM_NAMESPACE. Pull it in
 * first so its guard keeps those mappings out of the way, rename the reference
 * definitions, then restore the mapping for the replacements below. */
#include "ntt.h"
#undef ntt
#undef invntt
#define ntt pqf_compass_ref_ntt
#define invntt pqf_compass_ref_invntt
#include "ntt.c"
#undef ntt
#undef invntt
#define ntt COMPASS_KEM_NAMESPACE(ntt)
#define invntt COMPASS_KEM_NAMESPACE(invntt)

#include <riscv_vector.h>

#define PQF_BARRETT_V ((int16_t)(((1 << 26) + (COMPASS_KEM_Q >> 1)) / COMPASS_KEM_Q))

static inline vint16m1_t pqf_mont16(vint16m1_t b, int16_t zeta, size_t vl)
{
    vint16m1_t lo = __riscv_vmul_vx_i16m1(b, zeta, vl);
    vint16m1_t hi = __riscv_vmulh_vx_i16m1(b, zeta, vl);
    vint16m1_t m = __riscv_vmul_vx_i16m1(lo, QINV, vl);
    vint16m1_t mq_lo = __riscv_vmul_vx_i16m1(m, COMPASS_KEM_Q, vl);
    vint16m1_t mq_hi = __riscv_vmulh_vx_i16m1(m, COMPASS_KEM_Q, vl);
    vbool16_t borrow = __riscv_vmsltu_vv_u16m1_b16(
        __riscv_vreinterpret_v_i16m1_u16m1(lo),
        __riscv_vreinterpret_v_i16m1_u16m1(mq_lo), vl);
    vint16m1_t r = __riscv_vsub_vv_i16m1(hi, mq_hi, vl);
    return __riscv_vsub_vx_i16m1_tum(borrow, r, r, 1, vl);
}

static inline vint16m1_t pqf_barrett16(vint16m1_t a, size_t vl)
{
    vint32m2_t w = __riscv_vwmul_vx_i32m2(a, PQF_BARRETT_V, vl);
    w = __riscv_vadd_vx_i32m2(w, 1 << 25, vl);
    w = __riscv_vsra_vx_i32m2(w, 26, vl);
    vuint16m1_t narrowed = __riscv_vnsrl_wx_u16m1(
        __riscv_vreinterpret_v_i32m2_u32m2(w), 0, vl);
    vint16m1_t t = __riscv_vmul_vx_i16m1(
        __riscv_vreinterpret_v_u16m1_i16m1(narrowed), COMPASS_KEM_Q, vl);
    return __riscv_vsub_vv_i16m1(a, t, vl);
}

void ntt(int16_t *r)
{
    unsigned k = 1;
    for (unsigned len = COMPASS_KEM_N >> 1; len >= 2; len >>= 1) {
        for (unsigned start = 0; start < COMPASS_KEM_N; start += len << 1) {
            const int16_t zeta = zetas[k++];
            int16_t *hi = r + start + len;
            unsigned j = 0;
            while (j < len) {
                size_t vl = __riscv_vsetvl_e16m1(len - j);
                vint16m1_t a = __riscv_vle16_v_i16m1(r + start + j, vl);
                vint16m1_t b = __riscv_vle16_v_i16m1(hi + j, vl);
                vint16m1_t t = pqf_mont16(b, zeta, vl);
                vint16m1_t sum = __riscv_vadd_vv_i16m1(a, t, vl);
                vint16m1_t dif = __riscv_vsub_vv_i16m1(a, t, vl);
#if COMPASS_KEM_Q == 7681
                sum = pqf_barrett16(sum, vl);
                dif = pqf_barrett16(dif, vl);
#endif
                __riscv_vse16_v_i16m1(r + start + j, sum, vl);
                __riscv_vse16_v_i16m1(hi + j, dif, vl);
                j += vl;
            }
        }
    }
}

void invntt(int16_t *r)
{
    const int16_t f = COMPASS_KEM_Q == 3329 ? 1441 : 1912;
    unsigned k = (COMPASS_KEM_N >> 1) - 1;
    for (unsigned len = 2; len <= (COMPASS_KEM_N >> 1); len <<= 1) {
        for (unsigned start = 0; start < COMPASS_KEM_N; start += len << 1) {
            const int16_t zeta = zetas[k--];
            int16_t *hi = r + start + len;
            unsigned j = 0;
            while (j < len) {
                size_t vl = __riscv_vsetvl_e16m1(len - j);
                vint16m1_t a = __riscv_vle16_v_i16m1(r + start + j, vl);
                vint16m1_t b = __riscv_vle16_v_i16m1(hi + j, vl);
                vint16m1_t sum = pqf_barrett16(__riscv_vadd_vv_i16m1(a, b, vl), vl);
                vint16m1_t dif = __riscv_vsub_vv_i16m1(b, a, vl);
#if COMPASS_KEM_Q == 7681
                dif = pqf_barrett16(dif, vl);
#endif
                __riscv_vse16_v_i16m1(r + start + j, sum, vl);
                __riscv_vse16_v_i16m1(hi + j, pqf_mont16(dif, zeta, vl), vl);
                j += vl;
            }
        }
    }
    unsigned j = 0;
    while (j < COMPASS_KEM_N) {
        size_t vl = __riscv_vsetvl_e16m1(COMPASS_KEM_N - j);
        vint16m1_t a = __riscv_vle16_v_i16m1(r + j, vl);
        __riscv_vse16_v_i16m1(r + j, pqf_mont16(a, f, vl), vl);
        j += vl;
    }
}
