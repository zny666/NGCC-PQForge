/* Scabbard NxN -> 2N-1 schoolbook polynomial multiply-accumulate over u16,
 * RVV e16 m4 (VLMAX 64 at VLEN=256; handles N_SM_16 = 16/32/64).
 * acc pre-zeroed by caller; acc[i+j] += a[i]*b[j]. Toom-Cook base (9 products).
 * ABI: a0=acc, a1=a, a2=b, a3=n. */
.text
.balign 4
.globl pqf_scabbard_mul16
.type pqf_scabbard_mul16, @function
pqf_scabbard_mul16:
    li t0, 0                    /* i */
.Lsm_i:
    slli t1, t0, 1
    add t1, a1, t1
    lhu t2, 0(t1)               /* a[i] */
    mv t3, a2                   /* b cursor */
    mv t4, a3                   /* remaining j */
    slli t5, t0, 1
    add t5, a0, t5              /* &acc[i] */
.Lsm_j:
    vsetvli t6, t4, e16, m4, ta, ma
    sub t4, t4, t6
    vle16.v v8, (t3)
    vmul.vx v12, v8, t2
    vle16.v v16, (t5)
    vadd.vv v16, v16, v12
    vse16.v v16, (t5)
    slli t6, t6, 1
    add t3, t3, t6
    add t5, t5, t6
    bnez t4, .Lsm_j
    addi t0, t0, 1
    blt t0, a3, .Lsm_i
    ret
.size pqf_scabbard_mul16, .-pqf_scabbard_mul16
.section .note.GNU-stack,"",@progbits
