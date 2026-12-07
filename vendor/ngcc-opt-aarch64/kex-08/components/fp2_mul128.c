/* NIIKE-lv128 Fp2 multiplication, isolated component.
 * SPDX-License-Identifier: Apache-2.0
 *
 * Preserve the submitted three-product formula and lazy radix-52 residues.
 * Inlining the original field operations removes eight external calls.
 * The original argument order also preserves out == a and out == b.
 */
#include <stdint.h>
#include <stdio.h>
#if defined(__clang__)
#pragma clang attribute push(__attribute__((always_inline)), apply_to = function)
#endif
#include "radix52.inc"
#if defined(__clang__)
#pragma clang attribute pop
#endif

typedef struct {
    uint64_t re[5], im[5];
} pqf_niike_fp2_128;

void pqf_niike_fp2_mul128(pqf_niike_fp2_128 *out,
                         const pqf_niike_fp2_128 *a,
                         const pqf_niike_fp2_128 *b)
{
    uint64_t t0[5], t1[5];
    modadd(a->re, a->im, t0);
    modadd(b->re, b->im, t1);
    modmul(t0, t1, t0);
    modmul(a->im, b->im, t1);
    modmul(a->re, b->re, out->re);
    modsub(t0, t1, out->im);
    modsub(out->im, out->re, out->im);
    modsub(out->re, t1, out->re);
}
