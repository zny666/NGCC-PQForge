/* PolarLAC FFT helpers, RVV e32 (8 complex int16 pairs per vector at VLEN=256).
 * pqf_pl_fft_combine: out[2k]=even[k]+mul_tw(odd[k],tw[k]),
 *                     out[2k+1]=even[k]-mul_tw(odd[k],tw[k])
 * with ci16_mul_tw semantics: t0=tw.re*d.re, t2=tw.im*d.im,
 * t1=(tw.re+tw.im)*(d.re+d.im), re=t0-t2, im=t1-t0-t2,
 * rsh32(x,8)=(x+128-(x>>>31))>>8 (logical sign), then (int16_t) truncation; component-wise
 * int16 wraparound add/sub. Bit-exact vs reference for all int16 inputs.
 * pqf_pl_fft_bound: reject iff any rsh32(re,8)^2+rsh32(im,8)^2 >= bound.
 * ABI combine: a0=even, a1=odd, a2=tw, a3=out, a4=uniq count.
 * ABI bound:   a0=uniq, a1=count, a2=bound; returns a0=1 within / 0 reject. */
.text
.balign 4
.globl pqf_pl_fft_combine
.type pqf_pl_fft_combine, @function
pqf_pl_fft_combine:
    li t0, 128
.Lfc_loop:
    vsetvli a5, a4, e32, m1, ta, ma
    sub a4, a4, a5
    vle32.v v1, (a1)          /* odd packed */
    vle32.v v2, (a2)          /* tw packed */
    vle32.v v3, (a0)          /* even packed */
    /* split odd -> d_re v4, d_im v5 */
    vsll.vi v4, v1, 16
    vsra.vi v4, v4, 16
    vsra.vi v5, v1, 16
    /* split tw -> tw_re v6, tw_im v7 */
    vsll.vi v6, v2, 16
    vsra.vi v6, v6, 16
    vsra.vi v7, v2, 16
    /* products */
    vmul.vv v8, v6, v4        /* t0 */
    vmul.vv v9, v7, v5        /* t2 */
    vadd.vv v10, v6, v7
    vadd.vv v11, v4, v5
    vmul.vv v10, v10, v11     /* t1 */
    vsub.vv v11, v8, v9       /* re */
    vsub.vv v12, v10, v8
    vsub.vv v12, v12, v9      /* im */
    /* rsh32(re,8), rsh32(im,8) */
    vsrl.vi v13, v11, 31
    vadd.vx v11, v11, t0
    vsub.vv v11, v11, v13
    vsra.vi v11, v11, 8
    vsrl.vi v13, v12, 31
    vadd.vx v12, v12, t0
    vsub.vv v12, v12, v13
    vsra.vi v12, v12, 8
    /* (int16_t) truncation */
    vsll.vi v11, v11, 16
    vsra.vi v11, v11, 16      /* tre */
    vsll.vi v12, v12, 16
    vsra.vi v12, v12, 16      /* tim */
    /* split even -> ere v15, eim v16 */
    vsll.vi v15, v3, 16
    vsra.vi v15, v15, 16
    vsra.vi v16, v3, 16
    /* out+ = even + t (componentwise int16 wrap); pack re zero-extended,
       im<<16 keeps only its low 16 bits */
    vadd.vv v17, v15, v11
    vadd.vv v18, v16, v12
    vsll.vi v17, v17, 16
    vsrl.vi v17, v17, 16
    vsll.vi v18, v18, 16
    vor.vv v17, v17, v18
    /* out- = even - t */
    vsub.vv v18, v15, v11
    vsub.vv v19, v16, v12
    vsll.vi v18, v18, 16
    vsrl.vi v18, v18, 16
    vsll.vi v19, v19, 16
    vor.vv v18, v18, v19
    vsseg2e32.v v17, (a3)
    slli a5, a5, 2
    add a0, a0, a5
    add a1, a1, a5
    add a2, a2, a5
    slli a5, a5, 1            /* out: 2 ci16 per k = 8 bytes */
    add a3, a3, a5
    bnez a4, .Lfc_loop
    ret
.size pqf_pl_fft_combine, .-pqf_pl_fft_combine

.globl pqf_pl_fft_bound
.type pqf_pl_fft_bound, @function
pqf_pl_fft_bound:
    li t0, 128
    addi t1, a2, -1           /* bound-1 */
    li t2, 0                  /* reject accumulator (sign bits) */
.Lfb_loop:
    vsetvli a5, a1, e32, m1, ta, ma
    sub a1, a1, a5
    vle32.v v1, (a0)
    vsll.vi v2, v1, 16
    vsra.vi v2, v2, 16        /* re */
    vsra.vi v3, v1, 16        /* im */
    vsrl.vi v4, v2, 31
    vadd.vx v2, v2, t0
    vsub.vv v2, v2, v4
    vsra.vi v2, v2, 8
    vsrl.vi v4, v3, 31
    vadd.vx v3, v3, t0
    vsub.vv v3, v3, v4
    vsra.vi v3, v3, 8
    vmul.vv v2, v2, v2
    vmul.vv v3, v3, v3
    vadd.vv v2, v2, v3        /* comp */
    vmsgt.vx v0, v2, t1       /* comp > bound-1 <=> comp >= bound */
    vcpop.m t3, v0
    or t2, t2, t3
    slli a5, a5, 2
    add a0, a0, a5
    bnez a1, .Lfb_loop
    seqz a0, t2               /* 1 = within bound, 0 = reject */
    ret
.size pqf_pl_fft_bound, .-pqf_pl_fft_bound
.section .note.GNU-stack,"",@progbits