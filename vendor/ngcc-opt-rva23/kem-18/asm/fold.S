/* Loong negacyclic fold + Mersenne reduction mod Q=8191 (2^13-1), RVV e32.
 * c[i] = standard_mod(t[i]-t[i+n]), branchless. ABI: a0=c(int16), a1=t(int32[2n]), a2=n. */
.text
.balign 4
.globl pqf_loong_fold
.type pqf_loong_fold, @function
pqf_loong_fold:
    mv t0, a2
    mv t1, a0
    mv t2, a1
    slli t3, a2, 2
    add t3, a1, t3              /* t[i+n] */
    li t4, 8191
    li t5, 0x1FFF
.Llf:
    vsetvli t6, t0, e32, m2, ta, ma
    sub t0, t0, t6
    vle32.v v8, (t2)
    vle32.v v10, (t3)
    vsub.vv v8, v8, v10         /* x */
    vmslt.vi v0, v8, 0          /* sign */
    vmv1r.v v16, v0             /* save sign mask */
    vneg.v v12, v8
    vmax.vv v8, v8, v12         /* |x| */
    vsrl.vi v12, v8, 13
    vand.vx v8, v8, t5
    vadd.vv v8, v8, v12
    vsrl.vi v12, v8, 13
    vand.vx v8, v8, t5
    vadd.vv v8, v8, v12         /* a folded */
    vsetvli zero, t6, e32, m2, tu, mu
    vmsgeu.vx v0, v8, t4        /* a>=Q */
    vsub.vx v8, v8, t4, v0.t    /* a-=Q where ge */
    vmsne.vi v0, v8, 0          /* a!=0 */
    vand.vv v0, v0, v16         /* fix = nz & sign */
    vrsub.vx v8, v8, t4, v0.t   /* a=Q-a where fix */
    vsetvli zero, t6, e16, m1, ta, ma
    vnclip.wx v18, v8, x0       /* e32->e16 */
    vse16.v v18, (t1)
    slli t6, t6, 2
    add t2, t2, t6
    add t3, t3, t6
    srli t6, t6, 1
    add t1, t1, t6
    bnez t0, .Llf
    ret
.size pqf_loong_fold, .-pqf_loong_fold
.section .note.GNU-stack,"",@progbits
