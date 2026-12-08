/* QILIN Qilinf RVV kernels (K3, VLEN=256).
 * State x[7][7] uint64 row-major; scratch y[35][7] uint64 row-major.
 * 7 independent columns / rows vectorized with e64 m2 (vl=7).
 * Requires v + zvbb (vror). */

.text

/* pqf_qilin_linear(uint64_t y[35][7], const uint64_t x[7][7])
 * a0 = y, a1 = x.  Builds the linear layer into y[0..6][0..6]. */
.globl pqf_qilin_linear
.type pqf_qilin_linear, @function
pqf_qilin_linear:
    /* copy x (49 words) -> y[0..6] (49 words contiguous) */
    li      t0, 49
    mv      t1, a1
    mv      t2, a0
Lcopy:
    vsetvli t3, t0, e64, m8, ta, ma
    vle64.v v8, (t1)
    vse64.v v8, (t2)
    slli    t4, t3, 3
    add     t1, t1, t4
    add     t2, t2, t4
    sub     t0, t0, t3
    bnez    t0, Lcopy

    /* feedback: for j=7..34, y[j][0..6] = y[n1][0..6] ^ ROL64(y[n2][0..6], m)
     * tables hold precomputed byte offsets (n*56) and ROR amounts ((64-m)&63). */
    li      t0, 7
    vsetvli zero, t0, e64, m2, ta, ma
    addi    a2, a0, 280
    addi    a3, a0, 112
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 392
    vse64.v v8, (a4)
    addi    a2, a0, 112
    addi    a3, a0, 224
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 448
    vse64.v v8, (a4)
    addi    a2, a0, 224
    addi    a3, a0, 56
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 504
    vse64.v v8, (a4)
    addi    a2, a0, 56
    addi    a3, a0, 336
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 560
    vse64.v v8, (a4)
    addi    a2, a0, 336
    addi    a3, a0, 168
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 616
    vse64.v v8, (a4)
    addi    a2, a0, 168
    addi    a3, a0, 0
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 672
    vse64.v v8, (a4)
    addi    a2, a0, 0
    addi    a3, a0, 392
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 63
    vxor.vv v8, v8, v10
    addi    a4, a0, 728
    vse64.v v8, (a4)
    addi    a2, a0, 392
    addi    a3, a0, 280
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 25
    vxor.vv v8, v8, v10
    addi    a4, a0, 784
    vse64.v v8, (a4)
    addi    a2, a0, 560
    addi    a3, a0, 672
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 41
    vxor.vv v8, v8, v10
    addi    a4, a0, 840
    vse64.v v8, (a4)
    addi    a2, a0, 616
    addi    a3, a0, 504
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 46
    vxor.vv v8, v8, v10
    addi    a4, a0, 896
    vse64.v v8, (a4)
    addi    a2, a0, 784
    addi    a3, a0, 728
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 18
    vxor.vv v8, v8, v10
    addi    a4, a0, 952
    vse64.v v8, (a4)
    addi    a2, a0, 448
    addi    a3, a0, 840
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 10
    vxor.vv v8, v8, v10
    addi    a4, a0, 1008
    vse64.v v8, (a4)
    addi    a2, a0, 896
    addi    a3, a0, 952
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 59
    vxor.vv v8, v8, v10
    addi    a4, a0, 1064
    vse64.v v8, (a4)
    addi    a2, a0, 672
    addi    a3, a0, 1008
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 49
    vxor.vv v8, v8, v10
    addi    a4, a0, 1120
    vse64.v v8, (a4)
    addi    a2, a0, 504
    addi    a3, a0, 1064
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 38
    vxor.vv v8, v8, v10
    addi    a4, a0, 1176
    vse64.v v8, (a4)
    addi    a2, a0, 728
    addi    a3, a0, 1120
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 31
    vxor.vv v8, v8, v10
    addi    a4, a0, 1232
    vse64.v v8, (a4)
    addi    a2, a0, 616
    addi    a3, a0, 1176
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 18
    vxor.vv v8, v8, v10
    addi    a4, a0, 1288
    vse64.v v8, (a4)
    addi    a2, a0, 448
    addi    a3, a0, 1232
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 20
    vxor.vv v8, v8, v10
    addi    a4, a0, 1344
    vse64.v v8, (a4)
    addi    a2, a0, 1008
    addi    a3, a0, 1288
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 55
    vxor.vv v8, v8, v10
    addi    a4, a0, 1400
    vse64.v v8, (a4)
    addi    a2, a0, 1064
    addi    a3, a0, 1344
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 34
    vxor.vv v8, v8, v10
    addi    a4, a0, 1456
    vse64.v v8, (a4)
    addi    a2, a0, 1120
    addi    a3, a0, 1344
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 1512
    vse64.v v8, (a4)
    addi    a2, a0, 1344
    addi    a3, a0, 1232
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 1568
    vse64.v v8, (a4)
    addi    a2, a0, 1232
    addi    a3, a0, 1400
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 1624
    vse64.v v8, (a4)
    addi    a2, a0, 1400
    addi    a3, a0, 1288
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 1680
    vse64.v v8, (a4)
    addi    a2, a0, 1288
    addi    a3, a0, 1176
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 1736
    vse64.v v8, (a4)
    addi    a2, a0, 1176
    addi    a3, a0, 1456
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vxor.vv v8, v8, v10
    addi    a4, a0, 1792
    vse64.v v8, (a4)
    addi    a2, a0, 1456
    addi    a3, a0, 1512
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 63
    vxor.vv v8, v8, v10
    addi    a4, a0, 1848
    vse64.v v8, (a4)
    addi    a2, a0, 1512
    addi    a3, a0, 1120
    vle64.v v8, (a2)
    vle64.v v10, (a3)
    vror.vi v10, v10, 25
    vxor.vv v8, v8, v10
    addi    a4, a0, 1904
    vse64.v v8, (a4)

    /* gather: y[i][j] = y[i+28][(7-i+j)%7], i=0..6 */
    la      t1, qilin_gidx    /* 7 index vectors of 7 u64, padded 64B */
    li      a2, 1568          /* &y[28][0] = 28*56 */
    add     a2, a2, a0
    mv      a4, a0            /* &y[0][0] */
    li      t4, 7
Lgather:
    vle64.v v8, (a2)
    vle64.v v12, (t1)         /* index vector for row i */
    vrgather.vv v10, v8, v12
    vse64.v v10, (a4)
    addi    a2, a2, 56
    addi    a4, a4, 56
    addi    t1, t1, 64
    addi    t4, t4, -1
    bnez    t4, Lgather
    ret
.size pqf_qilin_linear, .-pqf_qilin_linear

/* pqf_qilin_sbox(uint64_t x[7][7], const uint64_t y[7][7])
 * a0 = x, a1 = y.  Bitwise S-box across 7 rows (lanes = rows). */
.globl pqf_qilin_sbox
.type pqf_qilin_sbox, @function
pqf_qilin_sbox:
    li      t0, 7
    vsetvli zero, t0, e64, m2, ta, ma
    li      t6, 56            /* row stride */
    /* v_y0..v_y6 in v8,v10,v12,v14,v16,v18,v20 (m2 groups), lanes = rows */
    li      t1, 56
    mv      a2, a1
    vlse64.v v8, (a2), t1     /* y[*][0] */
    addi    a2, a2, 8
    vlse64.v v10, (a2), t1    /* y[*][1] */
    addi    a2, a2, 8
    vlse64.v v12, (a2), t1    /* y[*][2] */
    addi    a2, a2, 8
    vlse64.v v14, (a2), t1    /* y[*][3] */
    addi    a2, a2, 8
    vlse64.v v16, (a2), t1    /* y[*][4] */
    addi    a2, a2, 8
    vlse64.v v18, (a2), t1    /* y[*][5] */
    addi    a2, a2, 8
    vlse64.v v20, (a2), t1    /* y[*][6] */
    /* t0 = (y1 & y2) ^ y0 */
    vand.vv v22, v10, v12
    vxor.vv v22, v22, v8
    /* t1 = (y2 | y3) ^ y1 */
    vor.vv  v24, v12, v14
    vxor.vv v24, v24, v10
    /* t2 = (y3 & y4) ^ y2 */
    vand.vv v26, v14, v16
    vxor.vv v26, v26, v12
    /* t3 = (y4 | y5) ^ y3 */
    vor.vv  v28, v16, v18
    vxor.vv v28, v28, v14
    /* t4 = (y5 & y6) ^ y4 */
    vand.vv v30, v18, v20
    vxor.vv v30, v30, v16
    /* t5 = (~y6 & y0) ^ y5  = vandn(y0,y6) ^ y5 */
    vandn.vv v2, v8, v20
    vxor.vv v2, v2, v18
    /* t6 = (y0 | y1) ^ y6 */
    vor.vv  v4, v8, v10
    vxor.vv v4, v4, v20
    /* outputs: x[(i+k)%7][k] = combo_k(t), lane i -> row (i+k)%7.
     * combo vectors:
     *  c0 = (t0 & t5) ^ t2
     *  c1 = (t5 | t3) ^ t0
     *  c2 = (t3 & t1) ^ t5
     *  c3 = (t1 | t6) ^ t3
     *  c4 = (t6 & t4) ^ t1
     *  c5 = (~t4 & t2) ^ t6 = vandn(t2,t4) ^ t6
     *  c6 = (t2 | t0) ^ t4
     * store row-order via vrgather with idx_k[j]=(j-k+7)%7, then strided store. */
    /* c0 -> v6 */
    vand.vv v6, v22, v2
    vxor.vv v6, v6, v26
    /* c1 -> v8 (reuse y0 reg) */
    vor.vv  v8, v2, v28
    vxor.vv v8, v8, v22
    /* c2 -> v10 */
    vand.vv v10, v28, v24
    vxor.vv v10, v10, v2
    /* c3 -> v12 */
    vor.vv  v12, v24, v4
    vxor.vv v12, v12, v28
    /* c4 -> v14 */
    vand.vv v14, v4, v30
    vxor.vv v14, v14, v24
    /* c5 -> v16 */
    vandn.vv v16, v26, v30
    vxor.vv v16, v16, v4
    /* c6 -> v18 */
    vor.vv  v18, v26, v22
    vxor.vv v18, v18, v30
    /* store each c_k permuted to row order. idx tables qilin_sidx[k]. */
    la      t1, qilin_sidx
    li      t2, 56
    /* k=0 identity: store v6 directly -> x[*][0] */
    mv      a2, a0
    vsse64.v v6, (a2), t2
    /* k=1: v8 perm idx1 -> x[*][1] */
    addi    a3, t1, 64
    vle64.v v20, (a3)
    vrgather.vv v22, v8, v20
    addi    a2, a0, 8
    vsse64.v v22, (a2), t2
    /* k=2: v10 perm idx2 -> x[*][2] */
    addi    a3, t1, 128
    vle64.v v20, (a3)
    vrgather.vv v22, v10, v20
    addi    a2, a0, 16
    vsse64.v v22, (a2), t2
    /* k=3: v12 perm idx3 -> x[*][3] */
    addi    a3, t1, 192
    vle64.v v20, (a3)
    vrgather.vv v22, v12, v20
    addi    a2, a0, 24
    vsse64.v v22, (a2), t2
    /* k=4: v14 perm idx4 -> x[*][4] */
    addi    a3, t1, 256
    vle64.v v20, (a3)
    vrgather.vv v22, v14, v20
    addi    a2, a0, 32
    vsse64.v v22, (a2), t2
    /* k=5: v16 perm idx5 -> x[*][5] */
    addi    a3, t1, 320
    vle64.v v20, (a3)
    vrgather.vv v22, v16, v20
    addi    a2, a0, 40
    vsse64.v v22, (a2), t2
    /* k=6: v18 perm idx6 -> x[*][6] */
    addi    a3, t1, 384
    vle64.v v20, (a3)
    vrgather.vv v22, v18, v20
    addi    a2, a0, 48
    vsse64.v v22, (a2), t2
    ret
.size pqf_qilin_sbox, .-pqf_qilin_sbox

.section .rodata
.align 3
qilin_n1off:
    .quad 280,112,224,56,336,168,0,392,560,616,784,448,896,672,504,728,616,448,1008,1064,1120,1344,1232,1400,1288,1176,1456,1512
qilin_n2off:
    .quad 112,224,56,336,168,0,392,280,672,504,728,840,952,1008,1064,1120,1176,1232,1288,1344,1344,1232,1400,1288,1176,1456,1512,1120
qilin_ror:
    .quad 0,0,0,0,0,0,63,25,41,46,18,10,59,49,38,31,18,20,55,34,0,0,0,0,0,0,63,25
/* gather index vectors for linear layer: idx_i[j]=(7-i+j)%7, padded to 8 u64 (64B) */
.align 6
qilin_gidx:
    .quad 0,1,2,3,4,5,6,0   /* i=0 */
    .quad 6,0,1,2,3,4,5,0   /* i=1 */
    .quad 5,6,0,1,2,3,4,0   /* i=2 */
    .quad 4,5,6,0,1,2,3,0   /* i=3 */
    .quad 3,4,5,6,0,1,2,0   /* i=4 */
    .quad 2,3,4,5,6,0,1,0   /* i=5 */
    .quad 1,2,3,4,5,6,0,0   /* i=6 */
/* sbox store index vectors: idx_k[j]=(j-k+7)%7, padded 8 u64 */
.align 6
qilin_sidx:
    .quad 0,1,2,3,4,5,6,0   /* k=0 */
    .quad 6,0,1,2,3,4,5,0   /* k=1 */
    .quad 5,6,0,1,2,3,4,0   /* k=2 */
    .quad 4,5,6,0,1,2,3,0   /* k=3 */
    .quad 3,4,5,6,0,1,2,0   /* k=4 */
    .quad 2,3,4,5,6,0,1,0   /* k=5 */
    .quad 1,2,3,4,5,6,0,0   /* k=6 */