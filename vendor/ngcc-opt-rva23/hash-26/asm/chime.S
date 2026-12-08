/* CHIME permutation RVV (SpacemiT K3, VLEN=256, zvbb vror/vandn).
 * aarch64 FEAT_SHA3 schedule lessons applied: (1) 6-round register-renaming
 * unroll absorbs rp_fwd/rp_rev (zero branch-swap vmv); (2) independent rotates
 * and shuffles hoisted into one ILP stage before dependent accumulations;
 * (3) zvbb vror (1-op rotate) + vandn (2-op chi). Remainder rounds use the same
 * renaming+ILP bodies with per-mapping stores. Shuffles in e64, no vtype toggle:
 *   sh_0x4e(x)=gather(x,[1,0,3,2]); sh_0x39(x)=(x>>32)|(gather(x,[1,0,3,2])<<32).
 * State A0/A1/B0/B1/C0/C1 x uint64[4] (offsets 0/32/64/96/128/160), e64m1 vl=4.
 * ABI: a0=s, a1=n, a2=ARC. consts t0=5 t1=7 t5=32 a3=35 t6=33 a7=51. */

.macro SH39 dst, src
    vsrl.vx     \dst, \src, t5
    vrgather.vv v26, \src, v16
    vsll.vx     v26, v26, t5
    vor.vv      \dst, \dst, v26
.endm

.macro CHI3 A, B, C, tA, tB, tC
    vandn.vv \tA, \C, \B
    vandn.vv \tB, \A, \C
    vandn.vv \tC, \B, \A
    vxor.vv  \A, \A, \tA
    vxor.vv  \B, \B, \tB
    vxor.vv  \C, \C, \tC
.endm

/* two independent chi3 groups interleaved: 6 vandn (ILP) then 6 vxor */
.macro CHI6 A, B, C, D, E, F, t0, t1, t2, t3, t4, t5
    vandn.vv \t0, \C, \B
    vandn.vv \t1, \A, \C
    vandn.vv \t2, \B, \A
    vandn.vv \t3, \F, \E
    vandn.vv \t4, \D, \F
    vandn.vv \t5, \E, \D
    vxor.vv  \A, \A, \t0
    vxor.vv  \B, \B, \t1
    vxor.vv  \C, \C, \t2
    vxor.vv  \D, \D, \t3
    vxor.vv  \E, \E, \t4
    vxor.vv  \F, \F, \t5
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
    la      s1, Lidx93
    vle64.v v14, (s1)
    la      s1, Lidx128
    vle64.v v15, (s1)
    la      s1, LidxSWAP
    vle64.v v16, (s1)
    li      t0, 5
    li      t1, 7
    li      t5, 32
    li      a3, 35
    li      t6, 33
    li      a7, 51
    li      a4, 0
    blez    a1, Lstore_0

Lblock:
    addi    s1, a4, 6
    bgt     s1, a1, Lremainder
    /* round offset 0: A0=v8 A1=v9 B0=v10 B1=v11 C0=v12 C1=v13 */
    vror.vx v17, v8, a3
    vror.vx v18, v8, a7
    vror.vx v19, v9, t6
    SH39    v20, v13
    vrgather.vv v21, v8, v14
    vrgather.vv v22, v9, v15
    vxor.vv v11, v11, v20
    vxor.vv v11, v11, v19
    vxor.vv v10, v10, v9
    vxor.vv v12, v12, v17
    vxor.vv v13, v13, v18
    vmv.v.v v8, v21
    vmv.v.v v9, v22
    vxor.vv v12, v12, v11
    SH39    v23, v11
    vrgather.vv v24, v12, v16
    SH39    v25, v10
    vxor.vv v13, v13, v23
    vxor.vv v8, v8, v24
    vxor.vv v9, v9, v25
    vsll.vx v26, v8, t1
    vxor.vv v11, v11, v26
    vsrl.vx v26, v9, t0
    vxor.vv v13, v13, v26
    addi    s1, a4, 0
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v8, v8, s1
    CHI6    v8, v10, v12, v9, v11, v13, v17, v18, v19, v20, v21, v22
    /* round offset 1: A0=v13 A1=v8 B0=v9 B1=v10 C0=v11 C1=v12 */
    vror.vx v17, v13, a3
    vror.vx v18, v13, a7
    vror.vx v19, v8, t6
    SH39    v20, v12
    vrgather.vv v21, v13, v14
    vrgather.vv v22, v8, v15
    vxor.vv v10, v10, v20
    vxor.vv v10, v10, v19
    vxor.vv v9, v9, v8
    vxor.vv v11, v11, v17
    vxor.vv v12, v12, v18
    vmv.v.v v13, v21
    vmv.v.v v8, v22
    vxor.vv v11, v11, v10
    SH39    v23, v10
    vrgather.vv v24, v11, v16
    SH39    v25, v9
    vxor.vv v12, v12, v23
    vxor.vv v13, v13, v24
    vxor.vv v8, v8, v25
    vsll.vx v26, v13, t1
    vxor.vv v10, v10, v26
    vsrl.vx v26, v8, t0
    vxor.vv v12, v12, v26
    addi    s1, a4, 1
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v13, v13, s1
    CHI6    v13, v10, v12, v8, v9, v11, v17, v18, v19, v20, v21, v22
    /* round offset 2: A0=v12 A1=v13 B0=v8 B1=v9 C0=v10 C1=v11 */
    vror.vx v17, v12, a3
    vror.vx v18, v12, a7
    vror.vx v19, v13, t6
    SH39    v20, v11
    vrgather.vv v21, v12, v14
    vrgather.vv v22, v13, v15
    vxor.vv v9, v9, v20
    vxor.vv v9, v9, v19
    vxor.vv v8, v8, v13
    vxor.vv v10, v10, v17
    vxor.vv v11, v11, v18
    vmv.v.v v12, v21
    vmv.v.v v13, v22
    vxor.vv v10, v10, v9
    SH39    v23, v9
    vrgather.vv v24, v10, v16
    SH39    v25, v8
    vxor.vv v11, v11, v23
    vxor.vv v12, v12, v24
    vxor.vv v13, v13, v25
    vsll.vx v26, v12, t1
    vxor.vv v9, v9, v26
    vsrl.vx v26, v13, t0
    vxor.vv v11, v11, v26
    addi    s1, a4, 2
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v12, v12, s1
    CHI6    v12, v8, v10, v13, v9, v11, v17, v18, v19, v20, v21, v22
    /* round offset 3: A0=v11 A1=v12 B0=v13 B1=v8 C0=v9 C1=v10 */
    vror.vx v17, v11, a3
    vror.vx v18, v11, a7
    vror.vx v19, v12, t6
    SH39    v20, v10
    vrgather.vv v21, v11, v14
    vrgather.vv v22, v12, v15
    vxor.vv v8, v8, v20
    vxor.vv v8, v8, v19
    vxor.vv v13, v13, v12
    vxor.vv v9, v9, v17
    vxor.vv v10, v10, v18
    vmv.v.v v11, v21
    vmv.v.v v12, v22
    vxor.vv v9, v9, v8
    SH39    v23, v8
    vrgather.vv v24, v9, v16
    SH39    v25, v13
    vxor.vv v10, v10, v23
    vxor.vv v11, v11, v24
    vxor.vv v12, v12, v25
    vsll.vx v26, v11, t1
    vxor.vv v8, v8, v26
    vsrl.vx v26, v12, t0
    vxor.vv v10, v10, v26
    addi    s1, a4, 3
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v11, v11, s1
    CHI6    v11, v8, v10, v12, v13, v9, v17, v18, v19, v20, v21, v22
    /* round offset 4: A0=v12 A1=v13 B0=v8 B1=v9 C0=v10 C1=v11 */
    vror.vx v17, v12, a3
    vror.vx v18, v12, a7
    vror.vx v19, v13, t6
    SH39    v20, v11
    vrgather.vv v21, v12, v14
    vrgather.vv v22, v13, v15
    vxor.vv v9, v9, v20
    vxor.vv v9, v9, v19
    vxor.vv v8, v8, v13
    vxor.vv v10, v10, v17
    vxor.vv v11, v11, v18
    vmv.v.v v12, v21
    vmv.v.v v13, v22
    vxor.vv v10, v10, v9
    SH39    v23, v9
    vrgather.vv v24, v10, v16
    SH39    v25, v8
    vxor.vv v11, v11, v23
    vxor.vv v12, v12, v24
    vxor.vv v13, v13, v25
    vsll.vx v26, v12, t1
    vxor.vv v9, v9, v26
    vsrl.vx v26, v13, t0
    vxor.vv v11, v11, v26
    addi    s1, a4, 4
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v12, v12, s1
    CHI6    v12, v8, v10, v13, v9, v11, v17, v18, v19, v20, v21, v22
    /* round offset 5: A0=v13 A1=v8 B0=v9 B1=v10 C0=v11 C1=v12 */
    vror.vx v17, v13, a3
    vror.vx v18, v13, a7
    vror.vx v19, v8, t6
    SH39    v20, v12
    vrgather.vv v21, v13, v14
    vrgather.vv v22, v8, v15
    vxor.vv v10, v10, v20
    vxor.vv v10, v10, v19
    vxor.vv v9, v9, v8
    vxor.vv v11, v11, v17
    vxor.vv v12, v12, v18
    vmv.v.v v13, v21
    vmv.v.v v8, v22
    vxor.vv v11, v11, v10
    SH39    v23, v10
    vrgather.vv v24, v11, v16
    SH39    v25, v9
    vxor.vv v12, v12, v23
    vxor.vv v13, v13, v24
    vxor.vv v8, v8, v25
    vsll.vx v26, v13, t1
    vxor.vv v10, v10, v26
    vsrl.vx v26, v8, t0
    vxor.vv v12, v12, v26
    addi    s1, a4, 5
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v13, v13, s1
    CHI6    v13, v10, v12, v8, v9, v11, v17, v18, v19, v20, v21, v22
    addi    a4, a4, 6
    j       Lblock

Lremainder:
    addi    s1, a4, 0
    bge     s1, a1, Lstore_0
    /* round offset 0: A0=v8 A1=v9 B0=v10 B1=v11 C0=v12 C1=v13 */
    vror.vx v17, v8, a3
    vror.vx v18, v8, a7
    vror.vx v19, v9, t6
    SH39    v20, v13
    vrgather.vv v21, v8, v14
    vrgather.vv v22, v9, v15
    vxor.vv v11, v11, v20
    vxor.vv v11, v11, v19
    vxor.vv v10, v10, v9
    vxor.vv v12, v12, v17
    vxor.vv v13, v13, v18
    vmv.v.v v8, v21
    vmv.v.v v9, v22
    vxor.vv v12, v12, v11
    SH39    v23, v11
    vrgather.vv v24, v12, v16
    SH39    v25, v10
    vxor.vv v13, v13, v23
    vxor.vv v8, v8, v24
    vxor.vv v9, v9, v25
    vsll.vx v26, v8, t1
    vxor.vv v11, v11, v26
    vsrl.vx v26, v9, t0
    vxor.vv v13, v13, v26
    addi    s1, a4, 0
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v8, v8, s1
    CHI6    v8, v10, v12, v9, v11, v13, v17, v18, v19, v20, v21, v22
    addi    s1, a4, 1
    bge     s1, a1, Lstore_1
    /* round offset 1: A0=v13 A1=v8 B0=v9 B1=v10 C0=v11 C1=v12 */
    vror.vx v17, v13, a3
    vror.vx v18, v13, a7
    vror.vx v19, v8, t6
    SH39    v20, v12
    vrgather.vv v21, v13, v14
    vrgather.vv v22, v8, v15
    vxor.vv v10, v10, v20
    vxor.vv v10, v10, v19
    vxor.vv v9, v9, v8
    vxor.vv v11, v11, v17
    vxor.vv v12, v12, v18
    vmv.v.v v13, v21
    vmv.v.v v8, v22
    vxor.vv v11, v11, v10
    SH39    v23, v10
    vrgather.vv v24, v11, v16
    SH39    v25, v9
    vxor.vv v12, v12, v23
    vxor.vv v13, v13, v24
    vxor.vv v8, v8, v25
    vsll.vx v26, v13, t1
    vxor.vv v10, v10, v26
    vsrl.vx v26, v8, t0
    vxor.vv v12, v12, v26
    addi    s1, a4, 1
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v13, v13, s1
    CHI6    v13, v10, v12, v8, v9, v11, v17, v18, v19, v20, v21, v22
    addi    s1, a4, 2
    bge     s1, a1, Lstore_2
    /* round offset 2: A0=v12 A1=v13 B0=v8 B1=v9 C0=v10 C1=v11 */
    vror.vx v17, v12, a3
    vror.vx v18, v12, a7
    vror.vx v19, v13, t6
    SH39    v20, v11
    vrgather.vv v21, v12, v14
    vrgather.vv v22, v13, v15
    vxor.vv v9, v9, v20
    vxor.vv v9, v9, v19
    vxor.vv v8, v8, v13
    vxor.vv v10, v10, v17
    vxor.vv v11, v11, v18
    vmv.v.v v12, v21
    vmv.v.v v13, v22
    vxor.vv v10, v10, v9
    SH39    v23, v9
    vrgather.vv v24, v10, v16
    SH39    v25, v8
    vxor.vv v11, v11, v23
    vxor.vv v12, v12, v24
    vxor.vv v13, v13, v25
    vsll.vx v26, v12, t1
    vxor.vv v9, v9, v26
    vsrl.vx v26, v13, t0
    vxor.vv v11, v11, v26
    addi    s1, a4, 2
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v12, v12, s1
    CHI6    v12, v8, v10, v13, v9, v11, v17, v18, v19, v20, v21, v22
    addi    s1, a4, 3
    bge     s1, a1, Lstore_3
    /* round offset 3: A0=v11 A1=v12 B0=v13 B1=v8 C0=v9 C1=v10 */
    vror.vx v17, v11, a3
    vror.vx v18, v11, a7
    vror.vx v19, v12, t6
    SH39    v20, v10
    vrgather.vv v21, v11, v14
    vrgather.vv v22, v12, v15
    vxor.vv v8, v8, v20
    vxor.vv v8, v8, v19
    vxor.vv v13, v13, v12
    vxor.vv v9, v9, v17
    vxor.vv v10, v10, v18
    vmv.v.v v11, v21
    vmv.v.v v12, v22
    vxor.vv v9, v9, v8
    SH39    v23, v8
    vrgather.vv v24, v9, v16
    SH39    v25, v13
    vxor.vv v10, v10, v23
    vxor.vv v11, v11, v24
    vxor.vv v12, v12, v25
    vsll.vx v26, v11, t1
    vxor.vv v8, v8, v26
    vsrl.vx v26, v12, t0
    vxor.vv v10, v10, v26
    addi    s1, a4, 3
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v11, v11, s1
    CHI6    v11, v8, v10, v12, v13, v9, v17, v18, v19, v20, v21, v22
    addi    s1, a4, 4
    bge     s1, a1, Lstore_4
    /* round offset 4: A0=v12 A1=v13 B0=v8 B1=v9 C0=v10 C1=v11 */
    vror.vx v17, v12, a3
    vror.vx v18, v12, a7
    vror.vx v19, v13, t6
    SH39    v20, v11
    vrgather.vv v21, v12, v14
    vrgather.vv v22, v13, v15
    vxor.vv v9, v9, v20
    vxor.vv v9, v9, v19
    vxor.vv v8, v8, v13
    vxor.vv v10, v10, v17
    vxor.vv v11, v11, v18
    vmv.v.v v12, v21
    vmv.v.v v13, v22
    vxor.vv v10, v10, v9
    SH39    v23, v9
    vrgather.vv v24, v10, v16
    SH39    v25, v8
    vxor.vv v11, v11, v23
    vxor.vv v12, v12, v24
    vxor.vv v13, v13, v25
    vsll.vx v26, v12, t1
    vxor.vv v9, v9, v26
    vsrl.vx v26, v13, t0
    vxor.vv v11, v11, v26
    addi    s1, a4, 4
    slli    s1, s1, 3
    add     s1, a2, s1
    ld      s1, 0(s1)
    vxor.vx v12, v12, s1
    CHI6    v12, v8, v10, v13, v9, v11, v17, v18, v19, v20, v21, v22
    addi    s1, a4, 5
    bge     s1, a1, Lstore_5
Lstore_0:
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
    j       Lexit
Lstore_1:
    vse64.v v13, (a0)
    addi    s1, a0, 32
    vse64.v v8, (s1)
    addi    s1, a0, 64
    vse64.v v9, (s1)
    addi    s1, a0, 96
    vse64.v v10, (s1)
    addi    s1, a0, 128
    vse64.v v11, (s1)
    addi    s1, a0, 160
    vse64.v v12, (s1)
    j       Lexit
Lstore_2:
    vse64.v v12, (a0)
    addi    s1, a0, 32
    vse64.v v13, (s1)
    addi    s1, a0, 64
    vse64.v v8, (s1)
    addi    s1, a0, 96
    vse64.v v9, (s1)
    addi    s1, a0, 128
    vse64.v v10, (s1)
    addi    s1, a0, 160
    vse64.v v11, (s1)
    j       Lexit
Lstore_3:
    vse64.v v11, (a0)
    addi    s1, a0, 32
    vse64.v v12, (s1)
    addi    s1, a0, 64
    vse64.v v13, (s1)
    addi    s1, a0, 96
    vse64.v v8, (s1)
    addi    s1, a0, 128
    vse64.v v9, (s1)
    addi    s1, a0, 160
    vse64.v v10, (s1)
    j       Lexit
Lstore_4:
    vse64.v v12, (a0)
    addi    s1, a0, 32
    vse64.v v13, (s1)
    addi    s1, a0, 64
    vse64.v v8, (s1)
    addi    s1, a0, 96
    vse64.v v9, (s1)
    addi    s1, a0, 128
    vse64.v v10, (s1)
    addi    s1, a0, 160
    vse64.v v11, (s1)
    j       Lexit
Lstore_5:
    vse64.v v13, (a0)
    addi    s1, a0, 32
    vse64.v v8, (s1)
    addi    s1, a0, 64
    vse64.v v9, (s1)
    addi    s1, a0, 96
    vse64.v v10, (s1)
    addi    s1, a0, 128
    vse64.v v11, (s1)
    addi    s1, a0, 160
    vse64.v v12, (s1)
    j       Lexit
Lexit:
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
