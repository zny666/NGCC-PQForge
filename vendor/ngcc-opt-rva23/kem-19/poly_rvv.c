/* Lore sparse polynomial multiplication mod t on RVV.
 *
 * poly_sparse_mul_modt is the top hot spot of both L1 parameter sets (32.5% of
 * Lore-SHAKE-L1, 23.7% of Lore-SM3-L1) once Keccak/SM3 and the Toom-Cook base
 * case are optimised. For each nonzero term it accumulates
 * c_tmp[degree+j] += a_dense[j]*value over all LORE_N coefficients - a shifted
 * multiply-accumulate of one contiguous vector, which is what RVV does directly.
 *
 * Only the low log2(LORE_T) bits of the accumulator survive: the reference ends
 * with (c_tmp[j] - c_tmp[N+j]) & (LORE_T-1), and LORE_T is 2 or 4, which divides
 * 2^16. Accumulating in wrapping int16 therefore gives bit-identical output while
 * halving the accumulator's footprint and traffic - the function is bound by
 * that traffic, not by the multiply (a widening int32 version measured neutral).
 * Both arrays are typed, so every access is aligned by construction.
 *
 * The reference poly.c is included verbatim with this one symbol renamed, so
 * every other function, the CRT helpers and the per-level LORE_N/LORE_T come
 * from the workspace's own parameter directory.
 */
#include "poly.h"
#undef poly_sparse_mul_modt
#define poly_sparse_mul_modt pqf_ref_poly_sparse_mul_modt
#include "poly.c"
#undef poly_sparse_mul_modt
#define poly_sparse_mul_modt LORE_NAMESPACE(poly_sparse_mul_modt)

#include <riscv_vector.h>

void poly_sparse_mul_modt(poly *r, const poly *a_dense, const poly_sparse *b_sparse)
{
    int16_t c_tmp[2 * LORE_N] = {0};

    for (int i = 0; i < b_sparse->n_coeffs; i++) {
        uint16_t degree = b_sparse->pos[i];
        int16_t value = b_sparse->val[i];
        if (degree >= LORE_N) continue;
        int16_t *dst = c_tmp + degree;
        const int16_t *src = a_dense->coeffs;
        int j = 0;
        while (j < LORE_N) {
            size_t vl = __riscv_vsetvl_e16m2(LORE_N - j);
            vint16m2_t a = __riscv_vle16_v_i16m2(src + j, vl);
            vint16m2_t p = __riscv_vmul_vx_i16m2(a, value, vl);
            vint16m2_t c = __riscv_vle16_v_i16m2(dst + j, vl);
            __riscv_vse16_v_i16m2(dst + j, __riscv_vadd_vv_i16m2(c, p, vl), vl);
            j += vl;
        }
    }

    int j = 0;
    while (j < LORE_N) {
        size_t vl = __riscv_vsetvl_e16m2(LORE_N - j);
        vint16m2_t lo = __riscv_vle16_v_i16m2(c_tmp + j, vl);
        vint16m2_t hi = __riscv_vle16_v_i16m2(c_tmp + LORE_N + j, vl);
        vint16m2_t val = __riscv_vand_vx_i16m2(
            __riscv_vsub_vv_i16m2(lo, hi, vl), LORE_T - 1, vl);
#if LORE_T == 4
        vint16m2_t adj = __riscv_vand_vv_i16m2(
            __riscv_vsra_vx_i16m2(val, 1, vl), val, vl);
        val = __riscv_vsub_vv_i16m2(val, __riscv_vsll_vx_i16m2(adj, 2, vl), vl);
#endif
        __riscv_vse16_v_i16m2(r->coeffs + j, val, vl);
        j += vl;
    }
}
