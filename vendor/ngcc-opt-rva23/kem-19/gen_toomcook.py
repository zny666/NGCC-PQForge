#!/usr/bin/env python3
"""Generate the Lore Toom-Cook overlay from the reference toomcook.c.

Only karatsuba_simple's inner j loop is replaced; everything else - the
evaluation points, the seven sub-multiplications, the interpolation with its
int64 shifts, and poly_mul_acc's reduction - is the reference verbatim.
toomcook.c is byte-identical across all eight Lore parameter sets.

The inner loop is nine multiply-accumulates of a scalar a-side sum into a
contiguous j range of KARATSUBA_N/4 = LORE_N/16 = 32 int16 elements, which is
exactly one e16m2 group at VLEN=256. OVERFLOWING_MUL is (int16_t)((int32_t)x*y),
i.e. a wrapping 16-bit multiply, so vmul.vx reproduces it bit for bit, and every
accumulator addition is int16 wrapping as well.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REF = (ROOT / "vendor/ngcc/kem-19/Implementations and Test_Vectors/Implementations"
       / "Reference_Implementation/Lore-SHAKE/Lore-L1/toomcook.c")

VECTOR_LOOP = """        {
            /* a-side sums are loop-invariant in j; the reference recomputes them
             * per iteration from int16_t acc variables, so they wrap the same. */
            const int16_t s01 = (int16_t)(acc1 + acc2);
            const int16_t s23 = (int16_t)(acc3 + acc4);
            const int16_t s02 = (int16_t)(acc1 + acc3);
            const int16_t s13 = (int16_t)(acc2 + acc4);
            const int16_t s0123 = (int16_t)(s02 + s13);
            const unsigned Q = KARATSUBA_N / 4;
            size_t jj = 0;
            while (jj < Q) {
                size_t vl = __riscv_vsetvl_e16m2(Q - jj);
                vint16m2_t b0 = __riscv_vle16_v_i16m2(b_1 + jj, vl);
                vint16m2_t b1 = __riscv_vle16_v_i16m2(b_1 + jj + Q, vl);
                vint16m2_t b2 = __riscv_vle16_v_i16m2(b_1 + jj + 2 * Q, vl);
                vint16m2_t b3 = __riscv_vle16_v_i16m2(b_1 + jj + 3 * Q, vl);
                vint16m2_t b01 = __riscv_vadd_vv_i16m2(b0, b1, vl);
                vint16m2_t b23 = __riscv_vadd_vv_i16m2(b2, b3, vl);
                vint16m2_t b02 = __riscv_vadd_vv_i16m2(b0, b2, vl);
                vint16m2_t b13 = __riscv_vadd_vv_i16m2(b1, b3, vl);
                vint16m2_t b0123 = __riscv_vadd_vv_i16m2(b02, b13, vl);
                PQF_MAC(result_final + i + jj, acc1, b0, vl);
                PQF_MAC(result_final + i + jj + 2 * Q, acc2, b1, vl);
                PQF_MAC(d01 + i + jj, s01, b01, vl);
                PQF_MAC(result_final + i + jj + 4 * Q, acc3, b2, vl);
                PQF_MAC(result_final + i + jj + 6 * Q, acc4, b3, vl);
                PQF_MAC(d23 + i + jj, s23, b23, vl);
                PQF_MAC(result_d01 + i + jj, s02, b02, vl);
                PQF_MAC(result_d01 + i + jj + 2 * Q, s13, b13, vl);
                PQF_MAC(d0123 + i + jj, s0123, b0123, vl);
                jj += vl;
            }
        }
"""

MAC = """
/* Wrapping int16 multiply-accumulate into memory, matching OVERFLOWING_MUL and
 * the int16_t accumulator additions of the reference. */
#define PQF_MAC(dst, scalar, vec, vl)                                          \\
    __riscv_vse16_v_i16m2((dst), __riscv_vadd_vv_i16m2(                        \\
        __riscv_vle16_v_i16m2((dst), (vl)),                                    \\
        __riscv_vmul_vx_i16m2((vec), (scalar), (vl)), (vl)), (vl))
"""


def main():
    text = REF.read_text()
    start = text.index("        for (j = 0; j < KARATSUBA_N / 4; j++) {")
    depth, i = 0, start
    while True:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    end = i + 1
    while text[end] != "\n":
        end += 1
    out = text[:start] + VECTOR_LOOP.rstrip("\n") + text[end:]
    out = out.replace('#include <string.h>\n', '#include <string.h>\n#include <riscv_vector.h>\n' + MAC, 1)
    (HERE / "toomcook_rvv.c").write_text(out)
    print("toomcook_rvv.c:", len(out.splitlines()), "lines; replaced", end - start, "chars of inner loop")


if __name__ == "__main__":
    main()
