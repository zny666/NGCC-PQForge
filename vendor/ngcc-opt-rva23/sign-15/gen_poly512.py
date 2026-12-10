#!/usr/bin/env python3
"""Emit the lwrdsa512 polynomial multiplication glue for RVA23.

The reference carries three nested Toom-Cook-4 levels (512 -> 128 -> 32 -> 8)
in scalar uint64_t, with an 8x8 schoolbook base case.  perf on the adopted
build puts 75.6% of lwrdsa512's runtime in schoolbook_8 / toom4_32 /
toom4_128 / pol_mul, so this is the whole remaining hot spot.

Every operation in the reference's evaluation and interpolation is a uint64
add/sub/mul/shift, so the vectorization is mechanical: e64 lanes reproduce the
reference's wraparound exactly, including the mod-2^32 odd inverses
(2863311531, 954437177, 4008636143) and the >>3 / >>1 / >>2 steps.  No algebra
is re-derived.  The three levels collapse into one generic layer parameterized
by the slice length and the sub-product routine.

Everything after pol_mul is kept byte-for-byte from the reference.
"""
import pathlib
import re

import os
SB8_ONLY_MODE = os.environ.get("PQF_SB8_ONLY") == "1"
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REF = ROOT / "vendor/ngcc/sign-15/Implementation/Reference_Implementation/lwrdsa512/poly.c"

HEAD = """#include <riscv_vector.h>
"""

BODY = r"""
/* ---- RVV Toom-Cook-4 over uint64, three nested levels ---- */

#define PQF_INV3  2863311531ULL
#define PQF_INV9  954437177ULL
#define PQF_INV15 4008636143ULL

/* 8x8 -> 15, mod 2^64.  b stays in one e64m2 vector for the whole loop. */
static void schoolbook_8(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    size_t vl = __riscv_vsetvl_e64m2(N8);
    vuint64m2_t bv = __riscv_vle64_v_u64m2(b, vl);
    memset(res, 0, (2 * N8 - 1) * sizeof(uint64_t));
    for (int i = 0; i < N8; i++) {
        vuint64m2_t r = __riscv_vle64_v_u64m2(res + i, vl);
        r = __riscv_vadd_vv_u64m2(r, __riscv_vmul_vx_u64m2(bv, a[i], vl), vl);
        __riscv_vse64_v_u64m2(res + i, r, vl);
    }
}

typedef void (*pqf_submul)(const uint64_t *, const uint64_t *, uint64_t *);

/* One Toom-Cook-4 layer: 4*SB inputs, 8*SB-1 outputs.  Evaluation order is the
 * reference's aw1..aw7 = inf, 2, 1, -1, 1/2, -1/2, 0 (the 1/2 points scaled by
 * 8).  Interpolation is the reference's uint64 sequence verbatim. */
static void pqf_toom4(const uint64_t *a, const uint64_t *b, uint64_t *res,
                      int SB, pqf_submul sub)
{
    uint64_t aw[7][128], bw[7][128];
    uint64_t w[7][256];
    int j, m, off;
    size_t vl;

    memset(res, 0, (size_t)(8 * SB - 1) * sizeof(uint64_t));

    for (m = 0; m < 2; m++) {
        const uint64_t *src = m ? b : a;
        uint64_t (*dst)[128] = m ? bw : aw;
        off = 0;
        while (off < SB) {
            vl = __riscv_vsetvl_e64m4((size_t)(SB - off));
            vuint64m4_t r0 = __riscv_vle64_v_u64m4(src + off, vl);
            vuint64m4_t r1 = __riscv_vle64_v_u64m4(src + SB + off, vl);
            vuint64m4_t r2 = __riscv_vle64_v_u64m4(src + 2 * SB + off, vl);
            vuint64m4_t r3 = __riscv_vle64_v_u64m4(src + 3 * SB + off, vl);
            vuint64m4_t t0 = __riscv_vadd_vv_u64m4(r0, r2, vl);
            vuint64m4_t t1 = __riscv_vadd_vv_u64m4(r1, r3, vl);
            __riscv_vse64_v_u64m4(dst[2] + off, __riscv_vadd_vv_u64m4(t0, t1, vl), vl);
            __riscv_vse64_v_u64m4(dst[3] + off, __riscv_vsub_vv_u64m4(t0, t1, vl), vl);
            t0 = __riscv_vsll_vx_u64m4(
                     __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r0, 2, vl), r2, vl), 1, vl);
            t1 = __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r1, 2, vl), r3, vl);
            __riscv_vse64_v_u64m4(dst[4] + off, __riscv_vadd_vv_u64m4(t0, t1, vl), vl);
            __riscv_vse64_v_u64m4(dst[5] + off, __riscv_vsub_vv_u64m4(t0, t1, vl), vl);
            t0 = __riscv_vadd_vv_u64m4(
                     __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r3, 3, vl),
                                           __riscv_vsll_vx_u64m4(r2, 2, vl), vl),
                     __riscv_vadd_vv_u64m4(__riscv_vsll_vx_u64m4(r1, 1, vl), r0, vl), vl);
            __riscv_vse64_v_u64m4(dst[1] + off, t0, vl);
            __riscv_vse64_v_u64m4(dst[6] + off, r0, vl);
            __riscv_vse64_v_u64m4(dst[0] + off, r3, vl);
            off += (int)vl;
        }
    }

    for (j = 0; j < 7; j++)
        sub(aw[j], bw[j], w[j]);

    off = 0;
    while (off < 2 * SB - 1) {
        vl = __riscv_vsetvl_e64m2((size_t)(2 * SB - 1 - off));
        vuint64m2_t r0 = __riscv_vle64_v_u64m2(w[0] + off, vl);
        vuint64m2_t r1 = __riscv_vle64_v_u64m2(w[1] + off, vl);
        vuint64m2_t r2 = __riscv_vle64_v_u64m2(w[2] + off, vl);
        vuint64m2_t r3 = __riscv_vle64_v_u64m2(w[3] + off, vl);
        vuint64m2_t r4 = __riscv_vle64_v_u64m2(w[4] + off, vl);
        vuint64m2_t r5 = __riscv_vle64_v_u64m2(w[5] + off, vl);
        vuint64m2_t r6 = __riscv_vle64_v_u64m2(w[6] + off, vl);
        vuint64m2_t t;

        r1 = __riscv_vadd_vv_u64m2(r1, r4, vl);
        r5 = __riscv_vsub_vv_u64m2(r5, r4, vl);
        r3 = __riscv_vsrl_vx_u64m2(__riscv_vsub_vv_u64m2(r3, r2, vl), 1, vl);
        t = __riscv_vsll_vx_u64m2(r6, 6, vl);
        r4 = __riscv_vsub_vv_u64m2(__riscv_vsub_vv_u64m2(r4, r0, vl), t, vl);
        r4 = __riscv_vadd_vv_u64m2(__riscv_vsll_vx_u64m2(r4, 1, vl), r5, vl);
        r2 = __riscv_vadd_vv_u64m2(r2, r3, vl);
        t = __riscv_vsll_vx_u64m2(r2, 6, vl);
        r1 = __riscv_vsub_vv_u64m2(__riscv_vsub_vv_u64m2(r1, t, vl), r2, vl);
        r2 = __riscv_vsub_vv_u64m2(__riscv_vsub_vv_u64m2(r2, r6, vl), r0, vl);
        r1 = __riscv_vadd_vv_u64m2(r1, __riscv_vmul_vx_u64m2(r2, 45, vl), vl);
        t = __riscv_vsll_vx_u64m2(r2, 3, vl);
        r4 = __riscv_vsub_vv_u64m2(r4, t, vl);
        r4 = __riscv_vsrl_vx_u64m2(__riscv_vmul_vx_u64m2(r4, PQF_INV3, vl), 3, vl);
        r5 = __riscv_vadd_vv_u64m2(r5, r1, vl);
        t = __riscv_vsll_vx_u64m2(r3, 4, vl);
        r1 = __riscv_vadd_vv_u64m2(r1, t, vl);
        r1 = __riscv_vsrl_vx_u64m2(__riscv_vmul_vx_u64m2(r1, PQF_INV9, vl), 1, vl);
        r3 = __riscv_vrsub_vx_u64m2(__riscv_vadd_vv_u64m2(r3, r1, vl), 0, vl);
        t = __riscv_vsub_vv_u64m2(__riscv_vmul_vx_u64m2(r1, 30, vl), r5, vl);
        r5 = __riscv_vsrl_vx_u64m2(__riscv_vmul_vx_u64m2(t, PQF_INV15, vl), 2, vl);
        r2 = __riscv_vsub_vv_u64m2(r2, r4, vl);
        r1 = __riscv_vsub_vv_u64m2(r1, r5, vl);

        __riscv_vse64_v_u64m2(res + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + off, vl), r6, vl), vl);
        __riscv_vse64_v_u64m2(res + SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + SB + off, vl), r5, vl), vl);
        __riscv_vse64_v_u64m2(res + 2*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 2*SB + off, vl), r4, vl), vl);
        __riscv_vse64_v_u64m2(res + 3*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 3*SB + off, vl), r3, vl), vl);
        __riscv_vse64_v_u64m2(res + 4*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 4*SB + off, vl), r2, vl), vl);
        __riscv_vse64_v_u64m2(res + 5*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 5*SB + off, vl), r1, vl), vl);
        __riscv_vse64_v_u64m2(res + 6*SB + off, __riscv_vadd_vv_u64m2(
            __riscv_vle64_v_u64m2(res + 6*SB + off, vl), r0, vl), vl);
        off += (int)vl;
    }
}

static void toom4_32(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    pqf_toom4(a, b, res, N8, schoolbook_8);
}

static void toom4_128(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    pqf_toom4(a, b, res, N32, toom4_32);
}

static void toom_cook_4way(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    pqf_toom4(a, b, res, N128, toom4_128);
}

void pol_mul(poly *c, const poly *a, const poly *b) {
  unsigned int i;
  uint64_t r[2*N];
  uint64_t ai[N];
  uint64_t bi[N];

  for(i = 0; i < N; i++) {
    ai[i] = (uint64_t)a->coeffs[i] & (Q - 1);
    bi[i] = (uint64_t)b->coeffs[i] & (Q - 1);
  }

  for(i = 0; i < 2*N; i++)
    r[i] = 0;

  toom_cook_4way(ai, bi, r);

  for(i = N; i < 2*N-1; i++) {
    r[i-N] = (r[i-N] + Q - r[i]) & (Q - 1);
  }

  for(i = 0; i < N; i++)
    c->coeffs[i] = r[i];
}
"""


SB8_ONLY = r"""
/* 8x8 -> 15, mod 2^64.  b stays in one e64m2 vector for the whole loop.
 * The reference's Toom layers are left verbatim: gcc -O2 already
 * auto-vectorizes them (78 vector instructions in toom4_32), and a hand-written
 * generic layer measured slower than that.  Only this scalar base case gains. */
static void schoolbook_8(const uint64_t *a, const uint64_t *b, uint64_t *res)
{
    size_t vl = __riscv_vsetvl_e64m2(N8);
    vuint64m2_t bv = __riscv_vle64_v_u64m2(b, vl);
    memset(res, 0, (2 * N8 - 1) * sizeof(uint64_t));
    for (int i = 0; i < N8; i++) {
        vuint64m2_t r = __riscv_vle64_v_u64m2(res + i, vl);
        r = __riscv_vadd_vv_u64m2(r, __riscv_vmul_vx_u64m2(bv, a[i], vl), vl);
        __riscv_vse64_v_u64m2(res + i, r, vl);
    }
}
"""


def build():
    t = REF.read_text()
    start = t.index("static void schoolbook_8(")
    end = t.index("void poly_freeze(")
    if SB8_ONLY_MODE:
        body_end = t.index("static void toom4_32(")
        head = t[:start]
        if "#include <riscv_vector.h>" not in head:
            head = head.replace("#include <stdint.h>", "#include <stdint.h>\n#include <riscv_vector.h>", 1)
        return head + SB8_ONLY.lstrip("\n") + "\n" + t[body_end:]
    # keep the reference's includes, add riscv_vector.h
    head = t[:start]
    if "#include <riscv_vector.h>" not in head:
        head = head.replace("#include <stdint.h>", "#include <stdint.h>\n#include <riscv_vector.h>", 1)
    return head + BODY.lstrip("\n") + "\n" + t[end:]


if __name__ == "__main__":
    out = HERE / "poly_lwrdsa512.c"
    text = build()
    out.write_text(text)
    print("wrote", out, len(text.splitlines()), "lines")