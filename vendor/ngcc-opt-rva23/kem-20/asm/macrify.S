/* Frost matrix multiply-add row: out[i] += A[i]*sp (uint16 wrap), RVV e16 m8.
 * The generate-and-multiply hot loop (94% of Frost-384). ABI: a0=out, a1=A,
 * a2=sp (uint16), a3=n. */
.text
.balign 4
.globl pqf_frost_muladd_row
.type pqf_frost_muladd_row, @function
pqf_frost_muladd_row:
    mv t0, a3
    mv t1, a0
    mv t2, a1
.Lfm_row:
    vsetvli t3, t0, e16, m8, ta, ma
    sub t0, t0, t3
    vle16.v v8, (t2)
    vmul.vx v16, v8, a2
    vle16.v v24, (t1)
    vadd.vv v24, v24, v16
    vse16.v v24, (t1)
    slli t3, t3, 1
    add t1, t1, t3
    add t2, t2, t3
    bnez t0, .Lfm_row
    ret
.size pqf_frost_muladd_row, .-pqf_frost_muladd_row
.section .note.GNU-stack,"",@progbits
