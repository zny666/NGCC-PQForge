/* Reference dilithium/poly.c with poly_pointwise_montgomery and poly_add
 * vectorised. The reference is included by path so its own quoted includes
 * resolve inside dilithium/ - the DKE top level has headers of the same name
 * earlier on the include path. Its two definitions are renamed; internal calls
 * keep the reference form, external callers get the vector one.
 */
#include "reduce_inline.h"
#include "dilithium/poly.h"
#undef poly_add
#undef poly_pointwise_montgomery
#define poly_add pqf_dkex_ref_poly_add
#define poly_pointwise_montgomery pqf_dkex_ref_poly_pointwise_montgomery
#include "dilithium/poly.c"
#undef poly_add
#undef poly_pointwise_montgomery
#define poly_add DILITHIUM_NAMESPACE(poly_add)
#define poly_pointwise_montgomery DILITHIUM_NAMESPACE(poly_pointwise_montgomery)

#include <riscv_vector.h>

/* Same nine-instruction high/low Montgomery as ntt_rvv.c, at SEW=32. */
static inline vint32m2_t pqf_dkex_poly_mont(vint32m2_t x, vint32m2_t y, size_t vl)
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

void poly_pointwise_montgomery(poly *c, const poly *a, const poly *b)
{
    unsigned i = 0;
    while (i < N) {
        size_t vl = __riscv_vsetvl_e32m2(N - i);
        vint32m2_t av = __riscv_vle32_v_i32m2(a->coeffs + i, vl);
        vint32m2_t bv = __riscv_vle32_v_i32m2(b->coeffs + i, vl);
        __riscv_vse32_v_i32m2(c->coeffs + i, pqf_dkex_poly_mont(av, bv, vl), vl);
        i += vl;
    }
}

void poly_add(poly *c, const poly *a, const poly *b)
{
    unsigned i = 0;
    while (i < N) {
        size_t vl = __riscv_vsetvl_e32m2(N - i);
        vint32m2_t av = __riscv_vle32_v_i32m2(a->coeffs + i, vl);
        vint32m2_t bv = __riscv_vle32_v_i32m2(b->coeffs + i, vl);
        __riscv_vse32_v_i32m2(c->coeffs + i, __riscv_vadd_vv_i32m2(av, bv, vl), vl);
        i += vl;
    }
}
