/* PolarLAC SC decoder LLR kernels, RVV e64 (VLEN-agnostic vsetvli loops).
 * f(L1,L2) = sign(L1)*sign(L2)*min(|L1|,|L2|)  (min-sum, exact incl. 0)
 * g(u,L1,L2) = (1-2u)*L1 + L2, u in {0,1}
 * sign/abs via (a^b)>>63 mask and vmax(v,-v); matches -fwrapv scalar
 * semantics for all int64 inputs (LLRs are bounded in practice).
 * ABI f: a0=dst, a1=a, a2=b, a3=n.
 * ABI g: a0=dst, a1=c bits, a2=c stride, a3=a, a4=b, a5=n.
 * dst must not alias a/b within a chunk (decoder segments satisfy this). */
.text
.balign 4
.globl pqf_pl_polar_f
.type pqf_pl_polar_f, @function
pqf_pl_polar_f:
    li t2, 63
.Lpf_loop:
    vsetvli t0, a3, e64, m1, ta, ma
    sub a3, a3, t0
    vle64.v v1, (a1)
    vle64.v v2, (a2)
    vxor.vv v3, v1, v2
    vsra.vx v3, v3, t2      /* sign-product mask 0/-1 */
    vneg.v v4, v1
    vmax.vv v4, v1, v4        /* |a| */
    vneg.v v5, v2
    vmax.vv v5, v2, v5        /* |b| */
    vmin.vv v4, v4, v5
    vxor.vv v4, v4, v3
    vsub.vv v4, v4, v3        /* conditional negate */
    vse64.v v4, (a0)
    slli t0, t0, 3
    add a0, a0, t0
    add a1, a1, t0
    add a2, a2, t0
    bnez a3, .Lpf_loop
    ret
.size pqf_pl_polar_f, .-pqf_pl_polar_f

.globl pqf_pl_polar_g
.type pqf_pl_polar_g, @function
pqf_pl_polar_g:
.Lpg_loop:
    vsetvli t0, a5, e64, m1, ta, ma
    sub a5, a5, t0
    vle64.v v1, (a3)
    vle64.v v2, (a4)
    vsetvli t1, t0, e8, mf8, ta, ma
    vlse8.v v3, (a1), a2
    vsetvli t1, t0, e64, m1, ta, ma
    vzext.vf8 v4, v3          /* u bits -> 0/1 */
    vneg.v v4, v4             /* mask 0/-1 */
    vxor.vv v1, v1, v4
    vsub.vv v1, v1, v4        /* (1-2u)*a */
    vadd.vv v1, v1, v2
    vse64.v v1, (a0)
    slli t0, t0, 3
    add a0, a0, t0
    add a3, a3, t0
    add a4, a4, t0
    srli t0, t0, 3
    mul t1, t0, a2
    add a1, a1, t1            /* c advances vl elements * stride */
    bnez a5, .Lpg_loop
    ret
.size pqf_pl_polar_g, .-pqf_pl_polar_g
.section .note.GNU-stack,"",@progbits