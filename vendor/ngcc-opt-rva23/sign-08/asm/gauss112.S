/* RVV CDF scan for Gaussian sampling: r = count of i where CDT112[i] < rand
 * (128-bit HI:LO comparison). Replaces the scalar CDTLEN-iteration loop.
 * ABI: a0=rand_lo, a1=rand_hi, a2=CDT_HI, a3=CDT_LO, a4=len; returns r in a0. */
.text
.balign 4
.globl pqf_gauss112_cdt
.type pqf_gauss112_cdt, @function
pqf_gauss112_cdt:
    li      t0, 0
    mv      t1, a2
    mv      t2, a3
    mv      t3, a4
    beqz    t3, Ldone
Lscan:
    vsetvli t4, t3, e64, m8, ta, ma
    vle64.v v8, (t1)            /* CDT_HI */
    vle64.v v16, (t2)           /* CDT_LO */
    vmsltu.vx v0, v8, a1        /* lt_hi: CDT_HI < rand_hi */
    vmseq.vx  v1, v8, a1        /* eq_hi */
    vmsltu.vx v2, v16, a0       /* lt_lo: CDT_LO < rand_lo */
    vmand.mm  v1, v1, v2        /* eq_hi && lt_lo */
    vmor.mm   v0, v0, v1        /* lt_hi || (eq_hi && lt_lo) */
    vcpop.m   t5, v0
    add     t0, t0, t5
    slli    t5, t4, 3
    add     t1, t1, t5
    add     t2, t2, t5
    sub     t3, t3, t4
    bnez    t3, Lscan
Ldone:
    mv      a0, t0
    ret
.size pqf_gauss112_cdt, .-pqf_gauss112_cdt
.section .note.GNU-stack,"",@progbits
