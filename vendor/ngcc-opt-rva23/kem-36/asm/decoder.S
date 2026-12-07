/* TRIKE bit-flip decoder RVV kernels (SpacemiT K3, VLEN=256).
 * Port of the AArch64 bit-plane parallel-counter decoder: UPC counts = sum of
 * D cyclic rotations of the syndrome, accumulated as 8 bit-planes of ripple-
 * carry counters over 64-bit words, thresholded by a planar borrow-subtract.
 * Wide element-wise bitwise ops map to K3's vector strength. e64 m4 = 16 words. */
.text
.balign 4
.globl pqf_upc_rot
.type pqf_upc_rot, @function
/* a0=&sp2[src0], a1=r(0..63), a2=planes, a3=n, a4=stride; planes pre-zeroed */
pqf_upc_rot:
    mv   t0, zero
    slli t1, a4, 3           /* stride8 */
.Lur_chunk:
    sub  t2, a3, t0
    li   t3, 16
    bltu t2, t3, .Lur_vl
    mv   t2, t3
.Lur_vl:
    vsetvli t2, t2, e64, m4, ta, ma
    slli t3, t0, 3
    add  t3, a0, t3
    vle64.v v8, (t3)
    addi t3, t3, 8
    vle64.v v12, (t3)
    beqz a1, .Lur_r0
    vsrl.vx v16, v8, a1
    li   t3, 64
    sub  t3, t3, a1
    vsll.vx v28, v12, t3
    vor.vv  v16, v16, v28
    j    .Lur_carry
.Lur_r0:
    vmv.v.v v16, v8
.Lur_carry:
    slli t3, t0, 3
    add  t3, a2, t3
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t3, t3, t1
    vle64.v v20, (t3)
    vxor.vv v24, v20, v16
    vse64.v v24, (t3)
    vand.vv v16, v20, v16
    add  t0, t0, t2
    bltu t0, a3, .Lur_chunk
    ret
.size pqf_upc_rot, .-pqf_upc_rot

.balign 4
.globl pqf_flip
.type pqf_flip, @function
/* a0=e(uint64*), a1=planes, a2=tok(uint64[8]), a3=n, a4=stride.
 * e[j] ^= (count_j >= threshold) via planar borrow-subtract. */
pqf_flip:
    mv   t0, zero            /* j0 */
    slli t1, a4, 3           /* stride8 */
.Lfl_chunk:
    sub  t2, a3, t0
    li   t3, 16
    bltu t2, t3, .Lfl_vl
    mv   t2, t3
.Lfl_vl:
    vsetvli t2, t2, e64, m4, ta, ma
    vmv.v.i v16, 0           /* borrow = 0 */
    mv   t5, a2              /* tok ptr */
    ld   t4, 0(t5)           /* tok[0] */
    slli t3, t0, 3
    add  t3, a1, t3          /* planes + j0 */
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    add  t3, t3, t1
    vle64.v v8, (t3)        /* ai = plane pl */
    vmv.v.x v12, t4         /* bi = tok[pl] */
    vor.vv  v20, v12, v16   /* bi|borrow */
    vxor.vi v24, v8, -1     /* ~ai */
    vand.vv v20, v24, v20   /* ~ai&(bi|borrow) */
    vand.vv v24, v12, v16   /* bi&borrow */
    vor.vv  v16, v20, v24   /* borrow */
    addi t5, t5, 8          /* next tok */
    ld   t4, 0(t5)
    /* ge = ~borrow ; e[j0] ^= ge */
    vxor.vi v16, v16, -1
    slli t3, t0, 3
    add  t3, a0, t3
    vle64.v v8, (t3)
    vxor.vv v8, v8, v16
    vse64.v v8, (t3)
    add  t0, t0, t2
    bltu t0, a3, .Lfl_chunk
    ret
.size pqf_flip, .-pqf_flip
.section .note.GNU-stack,"",@progbits
