/* DKEX (Dilithium-style) NTT / inverse NTT on RVV, SEW=32.
 *
 * After inlining the reductions, invntt_tomont is 15.1% and ntt 9.2% of the
 * DKEX-512 flow. Butterflies vectorise over j inside a block while len >= 16;
 * for len 8/4/2/1 a block is narrower than a vector group, so those levels
 * vectorise ACROSS blocks instead: for a fixed j the a- and b-operands of every
 * block are strided by 2*len, and each block's zeta is a contiguous zetas entry.
 * That turns 64/128/256 one-lane iterations into 8/8/8 full-group ones.
 *
 * Montgomery uses the same high/low pair as the 16-bit kernels, at SEW=32:
 * lo=low32(x*y), hi=high32(x*y), t=low32(lo*QINV), result =
 * hi - high32(t*Q) - (lo <u low32(t*Q)), which is exactly
 * (x*y - t*Q) >> 32 with the reference's int32 truncation. Nine vector
 * instructions, no SEW change and no 64-bit group inside the butterfly.
 *
 * The reference ntt.c is retained verbatim (renamed) for its zetas table.
 */
#include "reduce_inline.h"
#include "dilithium/ntt.h"
#undef ntt
#undef invntt_tomont
#define ntt pqf_dkex_ref_ntt
#define invntt_tomont pqf_dkex_ref_invntt_tomont
#include "dilithium/ntt.c"
#undef ntt
#undef invntt_tomont
#define ntt DILITHIUM_NAMESPACE(ntt)
#define invntt_tomont DILITHIUM_NAMESPACE(invntt_tomont)

#include <riscv_vector.h>

static inline vint32m2_t pqf_dkex_mont_vv(vint32m2_t x, vint32m2_t y, size_t vl)
{
    vint32m2_t lo = __riscv_vmul_vv_i32m2(x, y, vl);
    vint32m2_t hi = __riscv_vmulh_vv_i32m2(x, y, vl);
    vint32m2_t t = __riscv_vmul_vx_i32m2(lo, QINV, vl);
    vint32m2_t tq_lo = __riscv_vmul_vx_i32m2(t, Q, vl);
    vint32m2_t tq_hi = __riscv_vmulh_vx_i32m2(t, Q, vl);
    vbool16_t borrow = __riscv_vmsltu_vv_u32m2_b16(
        __riscv_vreinterpret_v_i32m2_u32m2(lo),
        __riscv_vreinterpret_v_i32m2_u32m2(tq_lo), vl);
    vint32m2_t r = __riscv_vsub_vv_i32m2(hi, tq_hi, vl);
    return __riscv_vsub_vx_i32m2_tum(borrow, r, r, 1, vl);
}

static inline vint32m2_t pqf_dkex_mont_vx(vint32m2_t x, int32_t z, size_t vl)
{
    vint32m2_t lo = __riscv_vmul_vx_i32m2(x, z, vl);
    vint32m2_t hi = __riscv_vmulh_vx_i32m2(x, z, vl);
    vint32m2_t t = __riscv_vmul_vx_i32m2(lo, QINV, vl);
    vint32m2_t tq_lo = __riscv_vmul_vx_i32m2(t, Q, vl);
    vint32m2_t tq_hi = __riscv_vmulh_vx_i32m2(t, Q, vl);
    vbool16_t borrow = __riscv_vmsltu_vv_u32m2_b16(
        __riscv_vreinterpret_v_i32m2_u32m2(lo),
        __riscv_vreinterpret_v_i32m2_u32m2(tq_lo), vl);
    vint32m2_t r = __riscv_vsub_vv_i32m2(hi, tq_hi, vl);
    return __riscv_vsub_vx_i32m2_tum(borrow, r, r, 1, vl);
}

void ntt(int32_t a[N])
{
    unsigned k = 0;
    for (unsigned len = 128; len > 0; len >>= 1) {
        const unsigned nblocks = N / (2 * len);
        const unsigned kbase = k + 1;
        if (len >= 16) {
            for (unsigned b = 0; b < nblocks; ++b) {
                const int32_t zeta = zetas[++k];
                int32_t *ap = a + b * 2 * len, *bp = ap + len;
                unsigned j = 0;
                while (j < len) {
                    size_t vl = __riscv_vsetvl_e32m2(len - j);
                    vint32m2_t av = __riscv_vle32_v_i32m2(ap + j, vl);
                    vint32m2_t bv = __riscv_vle32_v_i32m2(bp + j, vl);
                    vint32m2_t t = pqf_dkex_mont_vx(bv, zeta, vl);
                    __riscv_vse32_v_i32m2(ap + j, __riscv_vadd_vv_i32m2(av, t, vl), vl);
                    __riscv_vse32_v_i32m2(bp + j, __riscv_vsub_vv_i32m2(av, t, vl), vl);
                    j += vl;
                }
            }
        } else {
            const ptrdiff_t stride = (ptrdiff_t)(2 * len * sizeof(int32_t));
            for (unsigned j = 0; j < len; ++j) {
                unsigned b = 0;
                while (b < nblocks) {
                    size_t vl = __riscv_vsetvl_e32m2(nblocks - b);
                    vint32m2_t zv = __riscv_vle32_v_i32m2(zetas + kbase + b, vl);
                    int32_t *ap = a + j + b * 2 * len, *bp = ap + len;
                    vint32m2_t av = __riscv_vlse32_v_i32m2(ap, stride, vl);
                    vint32m2_t bv = __riscv_vlse32_v_i32m2(bp, stride, vl);
                    vint32m2_t t = pqf_dkex_mont_vv(bv, zv, vl);
                    __riscv_vsse32_v_i32m2(ap, stride,
                        __riscv_vadd_vv_i32m2(av, t, vl), vl);
                    __riscv_vsse32_v_i32m2(bp, stride,
                        __riscv_vsub_vv_i32m2(av, t, vl), vl);
                    b += vl;
                }
            }
            k += nblocks;
        }
    }
}

void invntt_tomont(int32_t a[N])
{
    const int32_t f = 41978; /* mont^2/256 */
    unsigned k = 256;
    for (unsigned len = 1; len < N; len <<= 1) {
        const unsigned nblocks = N / (2 * len);
        const unsigned ktop = k;
        if (len >= 16) {
            for (unsigned b = 0; b < nblocks; ++b) {
                const int32_t zeta = -zetas[--k];
                int32_t *ap = a + b * 2 * len, *bp = ap + len;
                unsigned j = 0;
                while (j < len) {
                    size_t vl = __riscv_vsetvl_e32m2(len - j);
                    vint32m2_t av = __riscv_vle32_v_i32m2(ap + j, vl);
                    vint32m2_t bv = __riscv_vle32_v_i32m2(bp + j, vl);
                    vint32m2_t d = __riscv_vsub_vv_i32m2(av, bv, vl);
                    __riscv_vse32_v_i32m2(ap + j, __riscv_vadd_vv_i32m2(av, bv, vl), vl);
                    __riscv_vse32_v_i32m2(bp + j, pqf_dkex_mont_vx(d, zeta, vl), vl);
                    j += vl;
                }
            }
        } else {
            const ptrdiff_t stride = (ptrdiff_t)(2 * len * sizeof(int32_t));
            for (unsigned j = 0; j < len; ++j) {
                unsigned b = 0;
                while (b < nblocks) {
                    size_t vl = __riscv_vsetvl_e32m2(nblocks - b);
                    vint32m2_t zv = __riscv_vlse32_v_i32m2(zetas + ktop - 1 - b,
                                                           -(ptrdiff_t)sizeof(int32_t), vl);
                    zv = __riscv_vsub_vv_i32m2(__riscv_vmv_v_x_i32m2(0, vl), zv, vl);
                    int32_t *ap = a + j + b * 2 * len, *bp = ap + len;
                    vint32m2_t av = __riscv_vlse32_v_i32m2(ap, stride, vl);
                    vint32m2_t bv = __riscv_vlse32_v_i32m2(bp, stride, vl);
                    vint32m2_t d = __riscv_vsub_vv_i32m2(av, bv, vl);
                    __riscv_vsse32_v_i32m2(ap, stride,
                        __riscv_vadd_vv_i32m2(av, bv, vl), vl);
                    __riscv_vsse32_v_i32m2(bp, stride, pqf_dkex_mont_vv(d, zv, vl), vl);
                    b += vl;
                }
            }
            k -= nblocks;
        }
    }
    unsigned j = 0;
    while (j < N) {
        size_t vl = __riscv_vsetvl_e32m2(N - j);
        vint32m2_t av = __riscv_vle32_v_i32m2(a + j, vl);
        __riscv_vse32_v_i32m2(a + j, pqf_dkex_mont_vx(av, f, vl), vl);
        j += vl;
    }
}
