/* MasterCube MAndRXs RVV (SpacemiT K3, VLEN=256, zvbb vror).
 * state_r[i][j] = (ror16(x,alpha) & ror16(x,beta)) ^ ror16(x,gamma) ^ y
 * over 48 independent uint16 lanes (xy_slice[6][8]). e16 m4, vl=48.
 * ABI: a0=state_l, a1=state_r (uint16*), a2=alpha, a3=beta, a4=gamma. */
.text
.balign 4
.globl pqf_mc_mandrxs
.type pqf_mc_mandrxs, @function
pqf_mc_mandrxs:
    li   t0, 48
    vsetvli zero, t0, e16, m4, ta, ma
    vle16.v v8, (a0)        /* x */
    vle16.v v12, (a1)       /* y */
    vror.vx v16, v8, a2     /* a = ror(x,alpha) */
    vror.vx v20, v8, a3     /* b = ror(x,beta) */
    vror.vx v24, v8, a4     /* c = ror(x,gamma) */
    vand.vv v16, v16, v20   /* a & b */
    vxor.vv v16, v16, v24   /* ^ c */
    vxor.vv v16, v16, v12   /* ^ y */
    vse16.v v16, (a1)
    ret
.size pqf_mc_mandrxs, .-pqf_mc_mandrxs

/* ---- MasterCube round sub-ops RVV (residual-hotspot deepening) ---- */

/* ShiftRows: left row i rotate-left by i, right row i rotate-right by i.
 * a0=left uint16[48], a1=right uint16[48]. e16m4 vl=48, precomputed gather. */
.text
.balign 4
.globl pqf_mc_shiftrows
.type pqf_mc_shiftrows, @function
pqf_mc_shiftrows:
    li      t0, 48
    vsetvli zero, t0, e16, m4, ta, ma
    la      t1, Lidx_shift_l
    vle16.v v16, (t1)
    vle16.v v8, (a0)
    vrgather.vv v12, v8, v16
    vse16.v v12, (a0)
    la      t1, Lidx_shift_r
    vle16.v v16, (t1)
    vle16.v v8, (a1)
    vrgather.vv v12, v8, v16
    vse16.v v12, (a1)
    ret
.size pqf_mc_shiftrows, .-pqf_mc_shiftrows

/* CrossMixs: pair64[6][4], out[i]=x[i]^x[(i+1)%6]^x[(i+4)%6].
 * a0=state uint16[96] (=uint64[24]). e64m1 vl=4, six 32-byte blocks. */
.text
.balign 4
.globl pqf_mc_crossmixs
.type pqf_mc_crossmixs, @function
pqf_mc_crossmixs:
    li      t0, 4
    vsetvli zero, t0, e64, m1, ta, ma
    vle64.v v8, (a0)
    addi    t1, a0, 32
    vle64.v v9, (t1)
    addi    t1, a0, 64
    vle64.v v10, (t1)
    addi    t1, a0, 96
    vle64.v v11, (t1)
    addi    t1, a0, 128
    vle64.v v12, (t1)
    addi    t1, a0, 160
    vle64.v v13, (t1)
    vxor.vv v14, v8, v9
    vxor.vv v14, v14, v12       /* out0 = x0^x1^x4 */
    vxor.vv v15, v9, v10
    vxor.vv v15, v15, v13       /* out1 = x1^x2^x5 */
    vxor.vv v16, v10, v11
    vxor.vv v16, v16, v8        /* out2 = x2^x3^x0 */
    vxor.vv v17, v11, v12
    vxor.vv v17, v17, v9        /* out3 = x3^x4^x1 */
    vxor.vv v18, v12, v13
    vxor.vv v18, v18, v10       /* out4 = x4^x5^x2 */
    vxor.vv v19, v13, v8
    vxor.vv v19, v19, v11       /* out5 = x5^x0^x3 */
    vse64.v v14, (a0)
    addi    t1, a0, 32
    vse64.v v15, (t1)
    addi    t1, a0, 64
    vse64.v v16, (t1)
    addi    t1, a0, 96
    vse64.v v17, (t1)
    addi    t1, a0, 128
    vse64.v v18, (t1)
    addi    t1, a0, 160
    vse64.v v19, (t1)
    ret
.size pqf_mc_crossmixs, .-pqf_mc_crossmixs

/* MixColumns: groups (0,2,4),(1,3,5),(6,8,10),(7,9,11); per group
 * r0'=r2^r4, r2'=r0^r4, r4'=r0^r2^r4. a0=state uint16[96]. e16m1 vl=8. */
.macro MIXCOL o0, o2, o4
    addi    t1, a0, \o0
    vle16.v v8, (t1)
    addi    t1, a0, \o2
    vle16.v v9, (t1)
    addi    t1, a0, \o4
    vle16.v v10, (t1)
    vxor.vv v11, v9, v10        /* tmp0 = r2^r4 */
    vxor.vv v12, v8, v10        /* tmp1 = r0^r4 */
    vxor.vv v13, v8, v11        /* tmp2 = r0^tmp0 */
    addi    t1, a0, \o0
    vse16.v v11, (t1)           /* row[0+i] = tmp0 */
    addi    t1, a0, \o2
    vse16.v v12, (t1)           /* row[2+i] = tmp1 */
    addi    t1, a0, \o4
    vse16.v v13, (t1)           /* row[4+i] = tmp2 */
.endm
/* second-loop formula: r0'=r0^r4, r2'=r2^r4, r4'=r0^r2^r4 */
.macro MIXCOLB o0, o2, o4
    addi    t1, a0, \o0
    vle16.v v8, (t1)
    addi    t1, a0, \o2
    vle16.v v9, (t1)
    addi    t1, a0, \o4
    vle16.v v10, (t1)
    vxor.vv v11, v8, v10        /* tmp0 = r0^r4 */
    vxor.vv v12, v9, v10        /* tmp1 = r2^r4 */
    vxor.vv v13, v9, v11        /* tmp2 = r2^tmp0 */
    addi    t1, a0, \o0
    vse16.v v11, (t1)
    addi    t1, a0, \o2
    vse16.v v12, (t1)
    addi    t1, a0, \o4
    vse16.v v13, (t1)
.endm
.text
.balign 4
.globl pqf_mc_mixcolumns
.type pqf_mc_mixcolumns, @function
pqf_mc_mixcolumns:
    li      t0, 8
    vsetvli zero, t0, e16, m1, ta, ma
    MIXCOL  0, 32, 64
    MIXCOL  16, 48, 80
    MIXCOLB 96, 128, 160
    MIXCOLB 112, 144, 176
    ret
.size pqf_mc_mixcolumns, .-pqf_mc_mixcolumns

/* MixRows: per row x[j]=tmp[(j-2)%8]^tmp[j]^tmp[(j+2)%8].
 * a0=state uint16[96]; two 48-lane halves. e16m4 vl=48, precomputed gather. */
.text
.balign 4
.globl pqf_mc_mixrows
.type pqf_mc_mixrows, @function
pqf_mc_mixrows:
    li      t0, 48
    vsetvli zero, t0, e16, m4, ta, ma
    la      t1, Lidx_m2
    vle16.v v20, (t1)
    la      t1, Lidx_p2
    vle16.v v24, (t1)
    vle16.v v8, (a0)
    vrgather.vv v12, v8, v20
    vrgather.vv v16, v8, v24
    vxor.vv v12, v12, v8
    vxor.vv v12, v12, v16
    vse16.v v12, (a0)
    addi    t1, a0, 96
    vle16.v v8, (t1)
    vrgather.vv v12, v8, v20
    vrgather.vv v16, v8, v24
    vxor.vv v12, v12, v8
    vxor.vv v12, v12, v16
    vse16.v v12, (t1)
    ret
.size pqf_mc_mixrows, .-pqf_mc_mixrows

.section .rodata
.balign 4
Lidx_shift_l:
    .short 0, 1, 2, 3, 4, 5, 6, 7
    .short 9, 10, 11, 12, 13, 14, 15, 8
    .short 18, 19, 20, 21, 22, 23, 16, 17
    .short 27, 28, 29, 30, 31, 24, 25, 26
    .short 36, 37, 38, 39, 32, 33, 34, 35
    .short 45, 46, 47, 40, 41, 42, 43, 44
Lidx_shift_r:
    .short 0, 1, 2, 3, 4, 5, 6, 7
    .short 15, 8, 9, 10, 11, 12, 13, 14
    .short 22, 23, 16, 17, 18, 19, 20, 21
    .short 29, 30, 31, 24, 25, 26, 27, 28
    .short 36, 37, 38, 39, 32, 33, 34, 35
    .short 43, 44, 45, 46, 47, 40, 41, 42
Lidx_m2:
    .short 6, 7, 0, 1, 2, 3, 4, 5
    .short 14, 15, 8, 9, 10, 11, 12, 13
    .short 22, 23, 16, 17, 18, 19, 20, 21
    .short 30, 31, 24, 25, 26, 27, 28, 29
    .short 38, 39, 32, 33, 34, 35, 36, 37
    .short 46, 47, 40, 41, 42, 43, 44, 45
Lidx_p2:
    .short 2, 3, 4, 5, 6, 7, 0, 1
    .short 10, 11, 12, 13, 14, 15, 8, 9
    .short 18, 19, 20, 21, 22, 23, 16, 17
    .short 26, 27, 28, 29, 30, 31, 24, 25
    .short 34, 35, 36, 37, 38, 39, 32, 33
    .short 42, 43, 44, 45, 46, 47, 40, 41

.section .note.GNU-stack,"",@progbits

/* ---- fused 6x MAndRXs: left/right halves stay in registers across all 6 ---- */
/* l=v8(m4), r=v12(m4); temps v16/v20/v24(m4); consts t0=1 t1=5 t2=8 t3=9 t4=12 t5=14 */
.macro MCR1                       /* r = (l & ror(l,1)) ^ ror(l,8) ^ r */
    vror.vx v16, v8, t0
    vror.vx v20, v8, t2
    vand.vv v16, v8, v16
    vxor.vv v16, v16, v20
    vxor.vv v12, v12, v16
.endm
.macro MCL2                       /* l = (ror(r,14) & ror(r,5)) ^ r ^ l */
    vror.vx v16, v12, t5
    vror.vx v20, v12, t1
    vand.vv v16, v16, v20
    vxor.vv v16, v16, v12
    vxor.vv v8, v8, v16
.endm
.macro MCR3                       /* r = (ror(l,9) & ror(l,12)) ^ ror(l,8) ^ r */
    vror.vx v16, v8, t3
    vror.vx v20, v8, t4
    vand.vv v16, v16, v20
    vror.vx v24, v8, t2
    vxor.vv v16, v16, v24
    vxor.vv v12, v12, v16
.endm
.macro MCL6                       /* l = (ror(r,8) & ror(r,9)) ^ r ^ l */
    vror.vx v16, v12, t2
    vror.vx v20, v12, t3
    vand.vv v16, v16, v20
    vxor.vv v16, v16, v12
    vxor.vv v8, v8, v16
.endm
.macro MCLOAD
    li      t0, 1
    li      t1, 5
    li      t2, 8
    li      t3, 9
    li      t4, 12
    li      t5, 14
    li      a2, 48
    vsetvli zero, a2, e16, m4, ta, ma
    vle16.v v8, (a0)
    vle16.v v12, (a1)
.endm
.macro MCSTORE
    vse16.v v8, (a0)
    vse16.v v12, (a1)
    ret
.endm
.text
.balign 4
.globl pqf_mc_mandrxs6
.type pqf_mc_mandrxs6, @function
pqf_mc_mandrxs6:
    MCLOAD
    MCR1
    MCL2
    MCR3
    MCL2
    MCR1
    MCL6
    MCSTORE
.size pqf_mc_mandrxs6, .-pqf_mc_mandrxs6

.text
.balign 4
.globl pqf_mc_mandrxs6_inv
.type pqf_mc_mandrxs6_inv, @function
pqf_mc_mandrxs6_inv:
    MCLOAD
    MCL6
    MCR1
    MCL2
    MCR3
    MCL2
    MCR1
    MCSTORE
.size pqf_mc_mandrxs6_inv, .-pqf_mc_mandrxs6_inv
