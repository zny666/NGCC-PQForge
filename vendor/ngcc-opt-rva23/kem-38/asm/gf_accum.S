/* RVV GF(p) matrix-vector accumulator: accum[j] += scalar * row[j]
 * (uint32 accum, uint16 row). Used by gf_vec_mat_mul (delayed-mod).
 * ABI: a0=accum(uint32_t*), a1=row(const uint16_t*), a2=scalar(uint32), a3=n. */
.text
.balign 4
.globl pqf_gf_accum32
.type pqf_gf_accum32, @function
pqf_gf_accum32:
    mv      t0, a0
    mv      t1, a1
    mv      t2, a3
Lacc:
    vsetvli t3, t2, e16, m2, ta, ma
    vle16.v v16, (t1)
    vsetvli zero, t3, e32, m4, ta, ma
    vzext.vf2 v20, v16            /* u16 -> u32 (SEW=32 dest, m4-aligned v20) */
    vmul.vx v20, v20, a2          /* * scalar */
    vle32.v v24, (t0)
    vadd.vv v24, v24, v20
    vse32.v v24, (t0)
    slli    t4, t3, 1
    add     t1, t1, t4
    slli    t4, t3, 2
    add     t0, t0, t4
    sub     t2, t2, t3
    bnez    t2, Lacc
    ret
.size pqf_gf_accum32, .-pqf_gf_accum32
.section .note.GNU-stack,"",@progbits