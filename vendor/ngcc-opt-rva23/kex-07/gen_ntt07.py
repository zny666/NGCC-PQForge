#!/usr/bin/env python3
"""Generate the NEV-AKE NTT overlay from the reference ntt.c.

After the polynomial Karatsuba vectorisation, ntt is 27.8% and invntt 8.2% of the
NEV_AKE_1024_1409 flow. All nine published parameter sets use PARAM_Q 769
(NTT_DIM 128) or 1409 (NTT_DIM 64); those two branches are structurally identical
and differ only in NTT_DIM, the final scaling f and the Barrett constants, so one
vectorised pair serves both. The 641 and 3329 branches are left verbatim.

Butterflies vectorise over j inside a block while len >= 8. For len 4/2/1 a block
is narrower than a vector group, so those levels vectorise ACROSS blocks: for a
fixed j every block's operands are strided by 2*len and each block's zeta is a
contiguous zetas entry (descending for the inverse). Montgomery is the same
nine-instruction high/low pair used by the polynomial layer, at SEW=16.

Barrett widens because the reference computes ((int32)v*a + round) >> S and then
truncates to int16 before multiplying by q; vnsrl by 0 reproduces that truncation.
S is 25 for q=1409 and 24 for q=769, with round = 1<<(S-1) and v = ((1<<S)+q/2)/q,
which is exactly each branch's constant.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REF = (ROOT / "vendor/ngcc/kex-07/Implementations and Test_Vectors/Implementations"
       / "Reference_Implementation/NEV-AKE-C1-c/ntt.c")

HELPERS = """
#include <riscv_vector.h>
#include <stddef.h>

#if PARAM_Q == 1409 || PARAM_Q == 769

#if PARAM_Q == 1409
#define PQF_NEV_BS 25
#elif PARAM_Q == 769
#define PQF_NEV_BS 24
#endif

static inline vint16m2_t pqf_nev_mont_vx(vint16m2_t x, int16_t z, size_t vl)
{
    vint16m2_t lo = __riscv_vmul_vx_i16m2(x, z, vl);
    vint16m2_t hi = __riscv_vmulh_vx_i16m2(x, z, vl);
    vint16m2_t m = __riscv_vmul_vx_i16m2(lo, QINV, vl);
    vint16m2_t mq_lo = __riscv_vmul_vx_i16m2(m, PARAM_Q, vl);
    vint16m2_t mq_hi = __riscv_vmulh_vx_i16m2(m, PARAM_Q, vl);
    vbool8_t borrow = __riscv_vmsltu_vv_u16m2_b8(
        __riscv_vreinterpret_v_i16m2_u16m2(lo),
        __riscv_vreinterpret_v_i16m2_u16m2(mq_lo), vl);
    vint16m2_t r = __riscv_vsub_vv_i16m2(hi, mq_hi, vl);
    return __riscv_vsub_vx_i16m2_tum(borrow, r, r, 1, vl);
}

static inline vint16m2_t pqf_nev_mont_vv(vint16m2_t x, vint16m2_t y, size_t vl)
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

static inline vint16m2_t pqf_nev_barrett(vint16m2_t a, size_t vl)
{
    const int16_t v = (int16_t)(((1 << PQF_NEV_BS) + PARAM_Q / 2) / PARAM_Q);
    vint32m4_t w = __riscv_vwmul_vx_i32m4(a, v, vl);
    w = __riscv_vadd_vx_i32m4(w, 1 << (PQF_NEV_BS - 1), vl);
    w = __riscv_vsra_vx_i32m4(w, PQF_NEV_BS, vl);
    vint16m2_t t = __riscv_vreinterpret_v_u16m2_i16m2(
        __riscv_vnsrl_wx_u16m2(__riscv_vreinterpret_v_i32m4_u32m4(w), 0, vl));
    t = __riscv_vmul_vx_i16m2(t, PARAM_Q, vl);
    return __riscv_vsub_vv_i16m2(a, t, vl);
}

#endif /* PARAM_Q 1409 or 769 */
"""

NTT = """void ntt(int16_t *a) {
	unsigned k = 1;
	for (unsigned len = NTT_DIM / 2; len > 0; len >>= 1) {
		const unsigned nblocks = NTT_DIM / (2 * len);
		const unsigned kbase = k;
		if (len >= 8) {
			for (unsigned b = 0; b < nblocks; ++b) {
				const int16_t zeta = zetas[k++];
				int16_t *ap = a + b * 2 * len, *bp = ap + len;
				unsigned j = 0;
				while (j < len) {
					size_t vl = __riscv_vsetvl_e16m2(len - j);
					vint16m2_t av = __riscv_vle16_v_i16m2(ap + j, vl);
					vint16m2_t bv = __riscv_vle16_v_i16m2(bp + j, vl);
					vint16m2_t t = pqf_nev_mont_vx(bv, zeta, vl);
					__riscv_vse16_v_i16m2(ap + j, __riscv_vadd_vv_i16m2(av, t, vl), vl);
					__riscv_vse16_v_i16m2(bp + j, __riscv_vsub_vv_i16m2(av, t, vl), vl);
					j += vl;
				}
			}
		} else {
			const ptrdiff_t stride = (ptrdiff_t)(2 * len * sizeof(int16_t));
			for (unsigned j = 0; j < len; ++j) {
				unsigned b = 0;
				while (b < nblocks) {
					size_t vl = __riscv_vsetvl_e16m2(nblocks - b);
					vint16m2_t zv = __riscv_vle16_v_i16m2(zetas + kbase + b, vl);
					int16_t *ap = a + j + b * 2 * len, *bp = ap + len;
					vint16m2_t av = __riscv_vlse16_v_i16m2(ap, stride, vl);
					vint16m2_t bv = __riscv_vlse16_v_i16m2(bp, stride, vl);
					vint16m2_t t = pqf_nev_mont_vv(bv, zv, vl);
					__riscv_vsse16_v_i16m2(ap, stride, __riscv_vadd_vv_i16m2(av, t, vl), vl);
					__riscv_vsse16_v_i16m2(bp, stride, __riscv_vsub_vv_i16m2(av, t, vl), vl);
					b += vl;
				}
			}
			k += nblocks;
		}
	}
	unsigned i = 0;
	while (i < NTT_DIM) {
		size_t vl = __riscv_vsetvl_e16m2(NTT_DIM - i);
		vint16m2_t av = __riscv_vle16_v_i16m2(a + i, vl);
		__riscv_vse16_v_i16m2(a + i, pqf_nev_barrett(av, vl), vl);
		i += vl;
	}
}
"""

INVNTT = """void invntt(int16_t *a) {
	const int16_t f = __F__;
	unsigned k = NTT_DIM;
	for (unsigned len = 1; len < NTT_DIM; len <<= 1) {
		const unsigned nblocks = NTT_DIM / (2 * len);
		const unsigned ktop = k;
		if (len >= 8) {
			for (unsigned b = 0; b < nblocks; ++b) {
				const int16_t zeta = zetas[--k];
				int16_t *ap = a + b * 2 * len, *bp = ap + len;
				unsigned j = 0;
				while (j < len) {
					size_t vl = __riscv_vsetvl_e16m2(len - j);
					vint16m2_t av = __riscv_vle16_v_i16m2(ap + j, vl);
					vint16m2_t bv = __riscv_vle16_v_i16m2(bp + j, vl);
					vint16m2_t d = __riscv_vsub_vv_i16m2(bv, av, vl);
					__riscv_vse16_v_i16m2(ap + j,
						pqf_nev_barrett(__riscv_vadd_vv_i16m2(av, bv, vl), vl), vl);
					__riscv_vse16_v_i16m2(bp + j, pqf_nev_mont_vx(d, zeta, vl), vl);
					j += vl;
				}
			}
		} else {
			const ptrdiff_t stride = (ptrdiff_t)(2 * len * sizeof(int16_t));
			for (unsigned j = 0; j < len; ++j) {
				unsigned b = 0;
				while (b < nblocks) {
					size_t vl = __riscv_vsetvl_e16m2(nblocks - b);
					vint16m2_t zv = __riscv_vlse16_v_i16m2(zetas + ktop - 1 - b,
						-(ptrdiff_t)sizeof(int16_t), vl);
					int16_t *ap = a + j + b * 2 * len, *bp = ap + len;
					vint16m2_t av = __riscv_vlse16_v_i16m2(ap, stride, vl);
					vint16m2_t bv = __riscv_vlse16_v_i16m2(bp, stride, vl);
					vint16m2_t d = __riscv_vsub_vv_i16m2(bv, av, vl);
					__riscv_vsse16_v_i16m2(ap, stride,
						pqf_nev_barrett(__riscv_vadd_vv_i16m2(av, bv, vl), vl), vl);
					__riscv_vsse16_v_i16m2(bp, stride, pqf_nev_mont_vv(d, zv, vl), vl);
					b += vl;
				}
			}
			k -= nblocks;
		}
	}
	unsigned j = 0;
	while (j < NTT_DIM) {
		size_t vl = __riscv_vsetvl_e16m2(NTT_DIM - j);
		vint16m2_t av = __riscv_vle16_v_i16m2(a + j, vl);
		__riscv_vse16_v_i16m2(a + j, pqf_nev_mont_vx(av, f, vl), vl);
		j += vl;
	}
}
"""


def replace_function(t, start, replacement):
    i = t.index("{", start)
    depth = 0
    while True:
        if t[i] == "{":
            depth += 1
        elif t[i] == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    return t[:start] + replacement.rstrip("\n") + t[i + 1:]


def main():
    text = REF.read_text()
    for q in (1409, 769):
        marker = "#elif PARAM_Q == %d" % q if q != 1409 else "#elif PARAM_Q == 1409"
        seg_start = text.index(marker)
        seg_end = text.index("#elif", seg_start + 1) if "#elif" in text[seg_start + 1:] else len(text)
        seg_end = text.find("#elif", seg_start + 1)
        if seg_end == -1:
            seg_end = text.index("#endif", seg_start)
        seg = text[seg_start:seg_end]
        f = re.search(r"const int16_t f = (\d+);", seg).group(1)
        n_start = seg.index("void ntt(")
        seg = replace_function(seg, n_start, NTT)
        i_start = seg.index("void invntt(")
        seg = replace_function(seg, i_start, INVNTT.replace("__F__", f))
        text = text[:seg_start] + seg + text[seg_end:]
    anchor = '#include "reduce.h"'
    assert anchor in text
    text = text.replace(anchor, anchor + "\n" + HELPERS, 1)
    (HERE / "ntt_rvv.c").write_text(text)
    print("ntt_rvv.c:", len(text.splitlines()), "lines")


if __name__ == "__main__":
    main()
