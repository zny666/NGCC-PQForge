#!/usr/bin/env python3
"""Generate the NEV-AKE polynomial overlay from the reference poly.c.

mont_mul4 / mont_double_mul4 / mont_square4 are 27.3% / 2.9% / 8.5% of the
SM3-optimised build. Each loops over NTT_DIM independent 4-coefficient
Karatsuba products, and coefficient plane j is contiguous in that loop index, so
the instances vectorise directly with unit-stride loads - no transpose needed.

Arithmetic stays SEW=16. The reference keeps t[] in int32, but every value is
provably in int16 range: ntt() barrett-reduces its output, so |a| <= (q-1)/2 with
q <= 1409, the largest intermediate is t5-t9-t12 <= 9q = 12681, and products are
formed by the high/low pair below rather than stored. Montgomery uses
lo=low16(x*y), hi=high16(x*y), m=low16(lo*QINV), result = hi - high16(m*q) -
(lo <u low16(m*q)), which is exactly (x*y - m*q) >> 16 with the reference's
int16 truncation.

poly.c, ntt.c and reduce.h are byte-identical across all nine NEV-AKE variants;
PARAM_Q / NTT_DIM come from the workspace's own params.h.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REF = (ROOT / "vendor/ngcc/kex-07/Implementations and Test_Vectors/Implementations"
       / "Reference_Implementation/NEV-AKE-C1-c/poly.c")

HELPERS = """
#include <riscv_vector.h>

/* montgomery_reduce(x*y) for int16 x,y, nine vector instructions, no SEW change. */
static inline vint16m2_t pqf_nev_mont(vint16m2_t x, vint16m2_t y, size_t vl)
{
    vint16m2_t lo = __riscv_vmul_vv_i16m2(x, y, vl);
    vint16m2_t hi = __riscv_vmulh_vv_i16m2(x, y, vl);
    vint16m2_t m = __riscv_vmul_vx_i16m2(lo, QINV, vl);
    vint16m2_t mq_lo = __riscv_vmul_vx_i16m2(m, PARAM_Q, vl);
    vint16m2_t mq_hi = __riscv_vmulh_vx_i16m2(m, PARAM_Q, vl);
    vbool8_t borrow = __riscv_vmsltu_vv_u16m2_b8(
        __riscv_vreinterpret_v_i16m2_u16m2(lo),
        __riscv_vreinterpret_v_i16m2_u16m2(mq_lo), vl);
    vint16m2_t r = __riscv_vsub_vv_i16m2(hi, mq_hi, vl);
    return __riscv_vsub_vx_i16m2_tum(borrow, r, r, 1, vl);
}

#define PQF_LD(p, off) __riscv_vle16_v_i16m2((p) + (off) * NTT_DIM + i, vl)
#define PQF_ST(p, off, v) __riscv_vse16_v_i16m2((p) + (off) * NTT_DIM + i, (v), vl)
#define PQF_ADD(a, b) __riscv_vadd_vv_i16m2((a), (b), vl)
#define PQF_SUB(a, b) __riscv_vsub_vv_i16m2((a), (b), vl)

/* Shared Karatsuba body. twice_a reproduces mont_double_mul4's t[j] = 2*a[...],
 * which the reference computes in int32; the operands are barrett-reduced so the
 * doubling cannot leave int16 range. */
static inline void pqf_nev_mul4(int16_t *r, const int16_t *a, const int16_t *b, int twice_a)
{
    int i = 0;
    while (i < NTT_DIM) {
        size_t vl = __riscv_vsetvl_e16m2(NTT_DIM - i);
        vint16m2_t a0 = PQF_LD(a, 0), a1 = PQF_LD(a, 1), a2 = PQF_LD(a, 2), a3 = PQF_LD(a, 3);
        vint16m2_t b0 = PQF_LD(b, 0), b1 = PQF_LD(b, 1), b2 = PQF_LD(b, 2), b3 = PQF_LD(b, 3);
        if (twice_a) {
            a0 = __riscv_vsll_vx_i16m2(a0, 1, vl); a1 = __riscv_vsll_vx_i16m2(a1, 1, vl);
            a2 = __riscv_vsll_vx_i16m2(a2, 1, vl); a3 = __riscv_vsll_vx_i16m2(a3, 1, vl);
        }
        vint16m2_t t8 = pqf_nev_mont(a0, b0, vl);
        vint16m2_t t10 = pqf_nev_mont(a1, b1, vl);
        vint16m2_t t9 = PQF_SUB(PQF_SUB(pqf_nev_mont(PQF_ADD(a0, a1), PQF_ADD(b0, b1), vl), t8), t10);
        vint16m2_t t11 = pqf_nev_mont(a2, b2, vl);
        vint16m2_t t13 = pqf_nev_mont(a3, b3, vl);
        vint16m2_t t12 = PQF_SUB(PQF_SUB(pqf_nev_mont(PQF_ADD(a2, a3), PQF_ADD(b2, b3), vl), t11), t13);
        a0 = PQF_ADD(a0, a2); a1 = PQF_ADD(a1, a3);
        b0 = PQF_ADD(b0, b2); b1 = PQF_ADD(b1, b3);
        vint16m2_t t4 = pqf_nev_mont(a0, b0, vl);
        vint16m2_t t6 = pqf_nev_mont(a1, b1, vl);
        vint16m2_t t5 = PQF_SUB(PQF_SUB(pqf_nev_mont(PQF_ADD(a0, a1), PQF_ADD(b0, b1), vl), t4), t6);
        t4 = PQF_SUB(PQF_SUB(t4, t8), t11);
        t5 = PQF_SUB(PQF_SUB(t5, t9), t12);
        t6 = PQF_SUB(PQF_SUB(t6, t10), t13);
        PQF_ST(r, 0, t8);
        PQF_ST(r, 1, t9);
        PQF_ST(r, 2, PQF_ADD(t4, t10));
        PQF_ST(r, 3, t5);
        PQF_ST(r, 4, PQF_ADD(t6, t11));
        PQF_ST(r, 5, t12);
        PQF_ST(r, 6, t13);
        i += vl;
    }
}
"""

MUL4 = """static inline void mont_mul4(int16_t* r, const int16_t* a, const int16_t* b)
{
	pqf_nev_mul4(r, a, b, 0);
}
"""

DOUBLE4 = """static inline void mont_double_mul4(int16_t* r, const int16_t* a, const int16_t* b)
{
	pqf_nev_mul4(r, a, b, 1);
}
"""

SQUARE4 = """static inline void mont_square4(int16_t* r, const int16_t* a)
{
	int i = 0;
	while (i < NTT_DIM) {
		size_t vl = __riscv_vsetvl_e16m2(NTT_DIM - i);
		vint16m2_t t0 = PQF_LD(a, 0), t1 = PQF_LD(a, 1);
		vint16m2_t t2 = PQF_LD(a, 2), t3 = PQF_LD(a, 3);
		vint16m2_t t4 = pqf_nev_mont(t0, t0, vl);
		vint16m2_t t6 = pqf_nev_mont(t1, t1, vl);
		t0 = __riscv_vsll_vx_i16m2(t0, 1, vl);
		vint16m2_t t5 = pqf_nev_mont(t0, t1, vl);
		t1 = __riscv_vsll_vx_i16m2(t1, 1, vl);
		vint16m2_t t9 = pqf_nev_mont(t0, t2, vl);
		vint16m2_t t7 = PQF_SUB(pqf_nev_mont(PQF_ADD(t0, t1), PQF_ADD(t2, t3), vl), t9);
		vint16m2_t t8 = pqf_nev_mont(t1, t3, vl);
		t7 = PQF_SUB(t7, t8);
		t6 = PQF_ADD(t6, t9);
		vint16m2_t t11 = pqf_nev_mont(t2, t2, vl);
		t9 = pqf_nev_mont(__riscv_vsll_vx_i16m2(t2, 1, vl), t3, vl);
		vint16m2_t t10 = pqf_nev_mont(t3, t3, vl);
		t8 = PQF_ADD(t8, t11);
		PQF_ST(r, 0, t4);
		PQF_ST(r, 1, t5);
		PQF_ST(r, 2, t6);
		PQF_ST(r, 3, t7);
		PQF_ST(r, 4, t8);
		PQF_ST(r, 5, t9);
		PQF_ST(r, 6, t10);
		i += vl;
	}
}
"""


def replace_function(text, signature, replacement):
    start = text.index(signature)
    i = text.index("{", start)
    depth = 0
    while True:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    return text[:start] + replacement.rstrip("\n") + text[i + 1:]


def main():
    text = REF.read_text()
    text = replace_function(text, "static inline void mont_mul4(", MUL4)
    text = replace_function(text, "static inline void mont_double_mul4(", DOUBLE4)
    text = replace_function(text, "static inline void mont_square4(", SQUARE4)
    anchor = '#include "reduce.h"'
    assert anchor in text
    text = text.replace(anchor, anchor + "\n" + HELPERS, 1)
    (HERE / "poly_rvv.c").write_text(text)
    print("poly_rvv.c:", len(text.splitlines()), "lines")


if __name__ == "__main__":
    main()
