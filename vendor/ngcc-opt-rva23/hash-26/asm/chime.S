/* CHIME permutation RVV (SpacemiT K3, VLEN=256).
 * State p_state_t: A0[4],A1[4],B0[4],B1[4],C0[4],C1[4] (uint64, offsets 0/32/64/96/128/160).
 * Each 4-lane group maps to one e64m1 vector (vl=4). All shuffles expressed in e64
 * (no vtype toggling): sh_0x4e(x)=gather(x,[1,0,3,2]);
 * sh_0x39(x)=(x>>32) | ((gather(x,[1,0,3,2]) & 0xFFFFFFFF)<<32).
 * ABI: a0=p_state_t* s, a1=int n (rounds), a2=const uint64_t* ARC.
 * Scalar regs: a0=s a1=n a2=ARC a4=r a5=phase a6=subcount;
 * shift consts t0=5 t1=7 t2=13 t3=29 t4=31 t5=32 t6=33 a3=35 a7=51;
 * s0=vl/scratch s1=scratch (callee-saved). */

.macro ROL64 dst, src, klo, khi, t1, t2
    vsll.vx \t1, \src, \klo
    vsrl.vx \t2, \src, \khi
    vor.vv  \dst, \t1, \t2
.endm

/* dst = sh_0x39(src); hi/sw scratch; t5=32, v17=0xFFFFFFFF, v16=swap index */
.macro SH39 dst, src, hi, sw
    vsrl.vx     \hi, \src, t5
    vrgather.vv \sw, \src, v16
    vand.vv     \sw, \sw, v17
    vsll.vx     \sw, \sw, t5
    vor.vv      \dst, \hi, \sw
.endm

/* chi3 on groups A,B,C in place; scratch nb/nc/na/tA/tB/tC; v18=~0 */
.macro CHI3 A, B, C, nb, nc, na, tA, tB, tC
    vxor.vv \nb, \B, v18
    vxor.vv \nc, \C, v18
    vxor.vv \na, \A, v18
    vand.vv \tA, \nb, \C
    vand.vv \tB, \nc, \A
    vand.vv \tC, \na, \B
    vxor.vv \A, \A, \tA
    vxor.vv \B, \B, \tB
    vxor.vv \C, \C, \tC
.endm

.text
.balign 4
.globl pqf_chime_permute
.type pqf_chime_permute, @function
pqf_chime_permute:
    addi    sp, sp, -16
    sd      s0, 0(sp)
    sd      s1, 8(sp)

    li      s0, 4
    vsetvli zero, s0, e64, m1, ta, ma

    /* load state into v8..v13 */
    vle64.v v8, (a0)
    addi    s1, a0, 32
    vle64.v v9, (s1)
    addi    s1, a0, 64
    vle64.v v10, (s1)
    addi    s1, a0, 96
    vle64.v v11, (s1)
    addi    s1, a0, 128
    vle64.v v12, (s1)
    addi    s1, a0, 160
    vle64.v v13, (s1)

    /* constant shuffle indices */
    la      s1, Lidx93
    vle64.v v14, (s1)
    la      s1, Lidx128
    vle64.v v15, (s1)
    la      s1, LidxSWAP
    vle64.v v16, (s1)
    /* v17 = 0xFFFFFFFF per lane, v18 = ~0 */
    li      s1, 0xFFFFFFFF
    vmv.v.x v17, s1
    li      s1, -1
    vmv.v.x v18, s1

    /* shift-amount constants */
    li      t0, 5
    li      t1, 7
    li      t2, 13
    li      t3, 29
    li      t4, 31
    li      t5, 32
    li      t6, 33
    li      a3, 35
    li      a7, 51

    li      a4, 0           /* r */
    li      a5, 0           /* phase = (r/3)&1 */
    li      a6, 0           /* sub-count within phase */
    blez    a1, Lstore

Lloop:
    /* ---- lin_m39 ---- */
    SH39    v19, v13, v19, v20      /* B1 ^= sh_0x39(C1) */
    vxor.vv v11, v11, v19
    vxor.vv v10, v10, v9            /* B0 ^= A1 */
    ROL64   v19, v8, t3, a3, v19, v20   /* C0 ^= rol64(A0,29) */
    vxor.vv v12, v12, v19
    ROL64   v19, v9, t4, t6, v19, v20   /* B1 ^= rol64(A1,31) */
    vxor.vv v11, v11, v19
    ROL64   v19, v8, t2, a7, v19, v20   /* C1 ^= rol64(A0,13) */
    vxor.vv v13, v13, v19
    vxor.vv v12, v12, v11           /* C0 ^= B1 */
    vrgather.vv v19, v8, v14        /* A0 = pq_0x93(A0) */
    vmv.v.v v8, v19
    vrgather.vv v21, v12, v16       /* t(v21) = sh_0x4e(C0) */
    SH39    v19, v11, v19, v20      /* C1 ^= sh_0x39(B1) */
    vxor.vv v13, v13, v19
    vrgather.vv v19, v9, v15        /* A1 = p128_0x01(A1) */
    vmv.v.v v9, v19
    vxor.vv v8, v8, v21             /* A0 ^= t */
    SH39    v19, v10, v19, v20      /* A1 ^= sh_0x39(B0) */
    vxor.vv v9, v9, v19
    vsll.vx v19, v8, t1             /* B1 ^= (A0 << 7) */
    vxor.vv v11, v11, v19
    vsrl.vx v19, v9, t0             /* C1 ^= (A1 >> 5) */
    vxor.vv v13, v13, v19

    /* ---- A0 ^= ARC[r] ---- */
    slli    s1, a4, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v8, v8, s1

    /* ---- chi ---- */
    andi    s1, a4, 1
    bnez    s1, Lchi_odd
    CHI3    v8, v10, v12, v19, v20, v21, v22, v23, v24
    CHI3    v9, v11, v13, v19, v20, v21, v22, v23, v24
    j       Lrp
Lchi_odd:
    CHI3    v8, v11, v13, v19, v20, v21, v22, v23, v24
    CHI3    v9, v10, v12, v19, v20, v21, v22, v23, v24

Lrp:
    bnez    a5, Lrp_rev
    vmv.v.v v19, v8                 /* fwd: t=A0;A0=C1;C1=C0;C0=B1;B1=B0;B0=A1;A1=t */
    vmv.v.v v8, v13
    vmv.v.v v13, v12
    vmv.v.v v12, v11
    vmv.v.v v11, v10
    vmv.v.v v10, v9
    vmv.v.v v9, v19
    j       Ladv
Lrp_rev:
    vmv.v.v v19, v8                 /* rev: t=A0;A0=A1;A1=B0;B0=B1;B1=C0;C0=C1;C1=t */
    vmv.v.v v8, v9
    vmv.v.v v9, v10
    vmv.v.v v10, v11
    vmv.v.v v11, v12
    vmv.v.v v12, v13
    vmv.v.v v13, v19

Ladv:
    addi    a6, a6, 1
    li      s1, 3
    blt     a6, s1, Lno_toggle
    li      a6, 0
    xori    a5, a5, 1
Lno_toggle:
    addi    a4, a4, 1
    blt     a4, a1, Lloop

Lstore:
    vse64.v v8, (a0)
    addi    s1, a0, 32
    vse64.v v9, (s1)
    addi    s1, a0, 64
    vse64.v v10, (s1)
    addi    s1, a0, 96
    vse64.v v11, (s1)
    addi    s1, a0, 128
    vse64.v v12, (s1)
    addi    s1, a0, 160
    vse64.v v13, (s1)

    ld      s0, 0(sp)
    ld      s1, 8(sp)
    addi    sp, sp, 16
    ret
.size pqf_chime_permute, .-pqf_chime_permute

.section .rodata
.balign 8
Lidx93:   .dword 3, 0, 1, 2
Lidx128:  .dword 2, 3, 0, 1
LidxSWAP: .dword 1, 0, 3, 2