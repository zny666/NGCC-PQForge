/* Loong schoolbook polynomial multiply-accumulate, RVV widening e16->e32.
 * t[2n] int32 pre-zeroed; t[i+j] += (int32)a[i]*b[j] (signed int16 operands).
 * ABI: a0=t, a1=a, a2=b, a3=n. */
.text
.balign 4
.globl pqf_loong_mulacc
.type pqf_loong_mulacc, @function
pqf_loong_mulacc:
    li t0, 0                    /* i */
.Ll_i:
    slli t1, t0, 1
    add t1, a1, t1
    lh t2, 0(t1)                /* a[i] signed */
    mv t3, a2                   /* b cursor */
    mv t4, a3                   /* remaining j */
    slli t5, t0, 2
    add t5, a0, t5              /* &t[i] (int32) */
.Ll_j:
    vsetvli t6, t4, e16, m1, ta, ma
    sub t4, t4, t6
    vle16.v v8, (t3)
    vwmul.vx v12, v8, t2        /* e32 m2 product */
    vsetvli zero, t6, e32, m2, ta, ma
    vle32.v v16, (t5)
    vadd.vv v16, v16, v12
    vse32.v v16, (t5)
    slli t6, t6, 1
    add t3, t3, t6              /* b += VL*2 */
    slli t6, t6, 1
    add t5, t5, t6              /* t += VL*4 */
    bnez t4, .Ll_j
    addi t0, t0, 1
    blt t0, a3, .Ll_i
    ret
.size pqf_loong_mulacc, .-pqf_loong_mulacc
.section .note.GNU-stack,"",@progbits
