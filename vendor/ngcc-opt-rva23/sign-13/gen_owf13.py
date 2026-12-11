#!/usr/bin/env python3
"""Splice owf_proof.c with a single-bit specialisation of quicksilver_mul.

In all four qs_gfN_mul_constraint loops both operands come from
quicksilver_combine_1_bit, so their .value is the field element 0 or 1. The
reference computes

    mac1 = (x.value + x.mac) * (y.value + y.mac)

with a second full field multiply. Over GF(2) that expands to

    mac1 = x.mac*y.mac + x.value*y.mac + y.value*x.mac + x.value*y.value

and with x.value, y.value in {0,1} the last three terms are conditional XORs.
mac0 is already x.mac*y.mac, so one field multiply per pair is enough. The
bits are taken from x->bit[i].value / y->bit[j].value, which is exactly what
combine_1_bit consumed, so the result is identical for every input. The
verifier path is untouched: it never reads .value and leaves mac1 zero.

owf_proof.c is byte-identical across all eight GreatWall parameters.

Usage: python3 gen_owf13.py [repo-root]
"""
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "../..").resolve()
REF = ROOT / "vendor/ngcc/sign-13/Implementations/Reference_Implementation/GreatWall128f"
OUT = pathlib.Path(__file__).resolve().parent

ANCHOR = '#include <string.h>\n'
OLD = "quicksilver_mul(state, x_bits[i], y_bits[j])"
NEW = ("pqf_qs_mul_1bit(state, x_bits[i], y_bits[j],\n"
       "                                    x->bit[i].value, y->bit[j].value)")

HELPER = """
/* x.value and y.value are 0 or 1 here, so the second field multiply of
 * quicksilver_mul collapses into conditional XORs. See gen_owf13.py. */
static inline quicksilver_vec_deg2 pqf_qs_mul_1bit(
    const quicksilver_state* state, quicksilver_vec_gfsecpar x, quicksilver_vec_gfsecpar y,
    poly1_vec xv, poly1_vec yv)
{
    quicksilver_vec_deg2 out;
    out.mac0 = poly_secpar_mul(x.mac, y.mac);
    out.mac1 = poly_2secpar_set_zero();
    if (!state->verifier)
    {
        const uint32_t a = (uint32_t)xv & 1u;
        const uint32_t b = (uint32_t)yv & 1u;
        poly_secpar_vec t = poly_secpar_set_zero();
        if (a)
            t = y.mac;
        if (b)
            t = poly_secpar_add(t, x.mac);
        if (a & b)
            t = poly_secpar_add(t, poly_secpar_set_low32(1));
        out.mac1 = poly_2secpar_add(out.mac0, poly_2secpar_from_secpar(t));
    }
    return out;
}
"""


def main():
    text = (REF / "owf_proof.c").read_text()
    assert text.count(ANCHOR) == 1
    assert text.count(OLD) == 4, text.count(OLD)
    text = text.replace(ANCHOR, ANCHOR + HELPER, 1)
    text = text.replace(OLD, NEW)
    (OUT / "owf_proof_rvv.c").write_text(
        '#define BLOCK_H 1\n#include "block_rvv.h"\n' + text)
    print("generated owf_proof_rvv.c (4 call sites specialised)")


if __name__ == "__main__":
    main()
