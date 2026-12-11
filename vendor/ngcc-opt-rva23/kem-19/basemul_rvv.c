/* Lore basemul4 across instances on RVV, SEW=16.
 *
 * After the Toom-Cook and sparse-multiply rounds, basemul4 is 22.8% of
 * Lore-SHAKE-L3. poly_mul_ntt calls it 128 times (64 iterations x two halves)
 * and instance m lives at coefficient offset 4*m, so the four coefficient planes
 * are strided by 8 bytes and the instances vectorise directly. The zeta for
 * instance m is zetas[64+m/2] with a sign flip on odd m, expanded once into a
 * 128-entry table so each chunk loads it contiguously.
 *
 * Montgomery is the nine-instruction high/low pair (q=257, QINV=-255), identical
 * to the reference's int64 expression including its int32 and int16 truncations.
 *
 * The reference accumulates c[7] in int32 because a sum of up to four fqmul
 * results is not guaranteed to fit int16 for arbitrary inputs, so the diagonals
 * accumulate with widening adds into e32 and only the final outputs narrow.
 *
 * LORE_N=512 (levels 1-3) uses basemul4; level 4 uses N=768/basemul6 and keeps
 * the reference poly_mul_ntt.
 */
#include "ntt.h"

#if LORE_N == 512
#undef poly_mul_ntt
#define poly_mul_ntt pqf_lore_ref_poly_mul_ntt
#include "ntt.c"
#undef poly_mul_ntt
/* ntt.h declares these without a namespace macro, unlike reduce.h. */

#include <riscv_vector.h>

static inline vint16m1_t pqf_lore_mont(vint16m1_t x, vint16m1_t y, size_t vl)
{
    vint16m1_t lo = __riscv_vmul_vv_i16m1(x, y, vl);
    vint16m1_t hi = __riscv_vmulh_vv_i16m1(x, y, vl);
    vint16m1_t m = __riscv_vmul_vx_i16m1(lo, -255, vl);
    vint16m1_t mq_lo = __riscv_vmul_vx_i16m1(m, LORE_Q, vl);
    vint16m1_t mq_hi = __riscv_vmulh_vx_i16m1(m, LORE_Q, vl);
    vbool16_t borrow = __riscv_vmsltu_vv_u16m1_b16(
        __riscv_vreinterpret_v_i16m1_u16m1(lo),
        __riscv_vreinterpret_v_i16m1_u16m1(mq_lo), vl);
    vint16m1_t r = __riscv_vsub_vv_i16m1(hi, mq_hi, vl);
    return __riscv_vsub_vx_i16m1_tum(borrow, r, r, 1, vl);
}

#define PQF_LDA(k) __riscv_vlse16_v_i16m1(a + (k) + 4 * m, 8, vl)
#define PQF_LDB(k) __riscv_vlse16_v_i16m1(b + (k) + 4 * m, 8, vl)
#define PQF_ACC(c, x, y) (c) = __riscv_vwadd_wv_i32m2((c), pqf_lore_mont((x), (y), vl), vl)
#define PQF_NARROW(c) __riscv_vreinterpret_v_u16m1_i16m1( \
    __riscv_vnsrl_wx_u16m1(__riscv_vreinterpret_v_i32m2_u32m2(c), 0, vl))

void poly_mul_ntt(int16_t r[LORE_N], const int16_t a[LORE_N], const int16_t b[LORE_N])
{
    int16_t zz[128];
    for (int i = 0; i < 64; ++i) {
        zz[2 * i] = zetas[64 + i];
        zz[2 * i + 1] = (int16_t)-zetas[64 + i];
    }
    unsigned m = 0;
    while (m < 128) {
        size_t vl = __riscv_vsetvl_e16m1(128 - m);
        vint16m1_t a0 = PQF_LDA(0), a1 = PQF_LDA(1), a2 = PQF_LDA(2), a3 = PQF_LDA(3);
        vint16m1_t b0 = PQF_LDB(0), b1 = PQF_LDB(1), b2 = PQF_LDB(2), b3 = PQF_LDB(3);
        vint16m1_t zv = __riscv_vle16_v_i16m1(zz + m, vl);
        vint32m2_t z = __riscv_vmv_v_x_i32m2(0, vl);
        vint32m2_t c0 = z, c1 = z, c2 = z, c3 = z, c4 = z, c5 = z, c6 = z;
        PQF_ACC(c0, a0, b0);
        PQF_ACC(c1, a0, b1); PQF_ACC(c1, a1, b0);
        PQF_ACC(c2, a0, b2); PQF_ACC(c2, a1, b1); PQF_ACC(c2, a2, b0);
        PQF_ACC(c3, a0, b3); PQF_ACC(c3, a1, b2); PQF_ACC(c3, a2, b1); PQF_ACC(c3, a3, b0);
        PQF_ACC(c4, a1, b3); PQF_ACC(c4, a2, b2); PQF_ACC(c4, a3, b1);
        PQF_ACC(c5, a2, b3); PQF_ACC(c5, a3, b2);
        PQF_ACC(c6, a3, b3);
        vint16m1_t t4 = pqf_lore_mont(PQF_NARROW(c4), zv, vl);
        vint16m1_t t5 = pqf_lore_mont(PQF_NARROW(c5), zv, vl);
        vint16m1_t t6 = pqf_lore_mont(PQF_NARROW(c6), zv, vl);
        __riscv_vsse16_v_i16m1(r + 0 + 4 * m, 8,
            __riscv_vadd_vv_i16m1(PQF_NARROW(c0), t4, vl), vl);
        __riscv_vsse16_v_i16m1(r + 1 + 4 * m, 8,
            __riscv_vadd_vv_i16m1(PQF_NARROW(c1), t5, vl), vl);
        __riscv_vsse16_v_i16m1(r + 2 + 4 * m, 8,
            __riscv_vadd_vv_i16m1(PQF_NARROW(c2), t6, vl), vl);
        __riscv_vsse16_v_i16m1(r + 3 + 4 * m, 8, PQF_NARROW(c3), vl);
        m += vl;
    }
}

#else
/* Level 4 uses N=768 / basemul6; keep the reference. */
#include "ntt.c"
#endif /* LORE_N == 512 */
