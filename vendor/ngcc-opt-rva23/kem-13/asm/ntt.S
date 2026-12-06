/* DKEM/ADKEX Ding NTT, RVV SEW=16 (generated). Montgomery borrow trick;
 * invNTT Barrett (vwmul v, +2^25, >>26, narrow, *q, sub); descending inv zetas. */
.text
.balign 4
.globl pqf_dke_ntt_256_3329
.type pqf_dke_ntt_256_3329, @function
pqf_dke_ntt_256_3329:
    li t1, -3327
    li t2, 3329
    mv a2, a0
    li t4, 1
    mv a2, a0
    li t5, 1
.Lf128_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 128
    mv a4, a2
    addi a5, a2, 256
.Lf128_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf128_256_3329_j
    addi a2, a2, 512
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf128_256_3329_b
    mv a2, a0
    li t5, 2
.Lf64_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 64
    mv a4, a2
    addi a5, a2, 128
.Lf64_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf64_256_3329_j
    addi a2, a2, 256
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf64_256_3329_b
    mv a2, a0
    li t5, 4
.Lf32_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 32
    mv a4, a2
    addi a5, a2, 64
.Lf32_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf32_256_3329_j
    addi a2, a2, 128
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf32_256_3329_b
    mv a2, a0
    li t5, 8
.Lf16_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 16
    mv a4, a2
    addi a5, a2, 32
.Lf16_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf16_256_3329_j
    addi a2, a2, 64
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf16_256_3329_b
    mv a2, a0
    li t5, 16
    li t5, 2
.Lfs8_256_3329_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 2
    sub a3, a3, t5
    li t6, 256
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 8
.Lfs8_256_3329_j:
    li t6, 32
    addi a5, a3, 16
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs8_256_3329_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs8_256_3329_c
    mv a2, a0
    li t5, 32
    li t5, 4
.Lfs4_256_3329_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 4
    sub a3, a3, t5
    li t6, 128
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 4
.Lfs4_256_3329_j:
    li t6, 16
    addi a5, a3, 8
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs4_256_3329_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs4_256_3329_c
    mv a2, a0
    li t5, 64
    li t5, 8
.Lfs2_256_3329_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 8
    sub a3, a3, t5
    li t6, 64
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 2
.Lfs2_256_3329_j:
    li t6, 8
    addi a5, a3, 4
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs2_256_3329_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs2_256_3329_c
    ret
.size pqf_dke_ntt_256_3329, .-pqf_dke_ntt_256_3329
.globl pqf_dke_invntt_256_3329
.type pqf_dke_invntt_256_3329, @function
pqf_dke_invntt_256_3329:
    li t1, -3327
    li t2, 3329
    li t6, 20159
    mv a7, t6
    li t4, 127
    mv a2, a0
    mv a2, a0
    li t5, 64
    li t5, 8
.Lis2_256_3329_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    li t3, -2
    vlse16.v v17, (t6), t3
    li a3, 8
    sub a3, a3, t5
    li t6, 64
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 2
.Lis2_256_3329_j:
    li t6, 8
    addi a5, a3, 4
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vv v10, v16, v17
    vmulh.vv v11, v16, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lis2_256_3329_j
    addi t4, t4, -8
    addi t5, t5, -1
    bnez t5, .Lis2_256_3329_c
    mv a2, a0
    li t5, 32
    li t5, 4
.Lis4_256_3329_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    li t3, -2
    vlse16.v v17, (t6), t3
    li a3, 4
    sub a3, a3, t5
    li t6, 128
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 4
.Lis4_256_3329_j:
    li t6, 16
    addi a5, a3, 8
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vv v10, v16, v17
    vmulh.vv v11, v16, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lis4_256_3329_j
    addi t4, t4, -8
    addi t5, t5, -1
    bnez t5, .Lis4_256_3329_c
    mv a2, a0
    li t5, 16
    li t5, 2
.Lis8_256_3329_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    li t3, -2
    vlse16.v v17, (t6), t3
    li a3, 2
    sub a3, a3, t5
    li t6, 256
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 8
.Lis8_256_3329_j:
    li t6, 32
    addi a5, a3, 16
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vv v10, v16, v17
    vmulh.vv v11, v16, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lis8_256_3329_j
    addi t4, t4, -8
    addi t5, t5, -1
    bnez t5, .Lis8_256_3329_c
    mv a2, a0
    li t5, 8
.Li16_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 16
    mv a4, a2
    addi a5, a2, 32
.Li16_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li16_256_3329_j
    addi a2, a2, 64
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li16_256_3329_b
    mv a2, a0
    li t5, 4
.Li32_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 32
    mv a4, a2
    addi a5, a2, 64
.Li32_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li32_256_3329_j
    addi a2, a2, 128
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li32_256_3329_b
    mv a2, a0
    li t5, 2
.Li64_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 64
    mv a4, a2
    addi a5, a2, 128
.Li64_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li64_256_3329_j
    addi a2, a2, 256
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li64_256_3329_b
    mv a2, a0
    li t5, 1
.Li128_256_3329_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 128
    mv a4, a2
    addi a5, a2, 256
.Li128_256_3329_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li128_256_3329_j
    addi a2, a2, 512
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li128_256_3329_b
    li t6, 1441
    li a3, 256
    mv a4, a0
.Lsc_256_3329:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vmul.vx v10, v8, t6
    vmulh.vx v11, v8, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v8, v11, v14
    li t3, 1
    vsub.vx v8, v8, t3, v0.t
    vse16.v v8, (a4)
    slli a6, a6, 1
    add a4, a4, a6
    bnez a3, .Lsc_256_3329
    ret
.size pqf_dke_invntt_256_3329, .-pqf_dke_invntt_256_3329
.globl pqf_dke_ntt_512_7681
.type pqf_dke_ntt_512_7681, @function
pqf_dke_ntt_512_7681:
    li t1, -7679
    li t2, 7681
    mv a2, a0
    li t4, 1
    mv a2, a0
    li t5, 1
.Lf256_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 256
    mv a4, a2
    addi a5, a2, 512
.Lf256_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf256_512_7681_j
    addi a2, a2, 1024
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf256_512_7681_b
    mv a2, a0
    li t5, 2
.Lf128_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 128
    mv a4, a2
    addi a5, a2, 256
.Lf128_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf128_512_7681_j
    addi a2, a2, 512
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf128_512_7681_b
    mv a2, a0
    li t5, 4
.Lf64_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 64
    mv a4, a2
    addi a5, a2, 128
.Lf64_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf64_512_7681_j
    addi a2, a2, 256
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf64_512_7681_b
    mv a2, a0
    li t5, 8
.Lf32_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 32
    mv a4, a2
    addi a5, a2, 64
.Lf32_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf32_512_7681_j
    addi a2, a2, 128
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf32_512_7681_b
    mv a2, a0
    li t5, 16
.Lf16_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 16
    mv a4, a2
    addi a5, a2, 32
.Lf16_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf16_512_7681_j
    addi a2, a2, 64
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf16_512_7681_b
    mv a2, a0
    li t5, 32
    li t5, 4
.Lfs8_512_7681_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 4
    sub a3, a3, t5
    li t6, 256
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 8
.Lfs8_512_7681_j:
    li t6, 32
    addi a5, a3, 16
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs8_512_7681_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs8_512_7681_c
    mv a2, a0
    li t5, 64
    li t5, 8
.Lfs4_512_7681_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 8
    sub a3, a3, t5
    li t6, 128
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 4
.Lfs4_512_7681_j:
    li t6, 16
    addi a5, a3, 8
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs4_512_7681_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs4_512_7681_c
    mv a2, a0
    li t5, 128
    li t5, 16
.Lfs2_512_7681_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 16
    sub a3, a3, t5
    li t6, 64
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 2
.Lfs2_512_7681_j:
    li t6, 8
    addi a5, a3, 4
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs2_512_7681_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs2_512_7681_c
    ret
.size pqf_dke_ntt_512_7681, .-pqf_dke_ntt_512_7681
.globl pqf_dke_invntt_512_7681
.type pqf_dke_invntt_512_7681, @function
pqf_dke_invntt_512_7681:
    li t1, -7679
    li t2, 7681
    li t6, 8737
    mv a7, t6
    li t4, 255
    mv a2, a0
    mv a2, a0
    li t5, 128
    li t5, 16
.Lis2_512_7681_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    li t3, -2
    vlse16.v v17, (t6), t3
    li a3, 16
    sub a3, a3, t5
    li t6, 64
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 2
.Lis2_512_7681_j:
    li t6, 8
    addi a5, a3, 4
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vv v10, v16, v17
    vmulh.vv v11, v16, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lis2_512_7681_j
    addi t4, t4, -8
    addi t5, t5, -1
    bnez t5, .Lis2_512_7681_c
    mv a2, a0
    li t5, 64
    li t5, 8
.Lis4_512_7681_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    li t3, -2
    vlse16.v v17, (t6), t3
    li a3, 8
    sub a3, a3, t5
    li t6, 128
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 4
.Lis4_512_7681_j:
    li t6, 16
    addi a5, a3, 8
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vv v10, v16, v17
    vmulh.vv v11, v16, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lis4_512_7681_j
    addi t4, t4, -8
    addi t5, t5, -1
    bnez t5, .Lis4_512_7681_c
    mv a2, a0
    li t5, 32
    li t5, 4
.Lis8_512_7681_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    li t3, -2
    vlse16.v v17, (t6), t3
    li a3, 4
    sub a3, a3, t5
    li t6, 256
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 8
.Lis8_512_7681_j:
    li t6, 32
    addi a5, a3, 16
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vv v10, v16, v17
    vmulh.vv v11, v16, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lis8_512_7681_j
    addi t4, t4, -8
    addi t5, t5, -1
    bnez t5, .Lis8_512_7681_c
    mv a2, a0
    li t5, 16
.Li16_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 16
    mv a4, a2
    addi a5, a2, 32
.Li16_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li16_512_7681_j
    addi a2, a2, 64
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li16_512_7681_b
    mv a2, a0
    li t5, 8
.Li32_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 32
    mv a4, a2
    addi a5, a2, 64
.Li32_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li32_512_7681_j
    addi a2, a2, 128
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li32_512_7681_b
    mv a2, a0
    li t5, 4
.Li64_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 64
    mv a4, a2
    addi a5, a2, 128
.Li64_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li64_512_7681_j
    addi a2, a2, 256
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li64_512_7681_b
    mv a2, a0
    li t5, 2
.Li128_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 128
    mv a4, a2
    addi a5, a2, 256
.Li128_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li128_512_7681_j
    addi a2, a2, 512
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li128_512_7681_b
    mv a2, a0
    li t5, 1
.Li256_512_7681_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 256
    mv a4, a2
    addi a5, a2, 512
.Li256_512_7681_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vadd.vv v15, v8, v9
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vsub.vv v16, v9, v8
    vmul.vx v10, v16, t6
    vmulh.vx v11, v16, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v16, v11, v14
    li t3, 1
    vsub.vx v16, v16, t3, v0.t
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Li256_512_7681_j
    addi a2, a2, 1024
    addi t4, t4, -1
    addi t5, t5, -1
    bnez t5, .Li256_512_7681_b
    li t6, 1912
    li a3, 512
    mv a4, a0
.Lsc_512_7681:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vmul.vx v10, v8, t6
    vmulh.vx v11, v8, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v8, v11, v14
    li t3, 1
    vsub.vx v8, v8, t3, v0.t
    vse16.v v8, (a4)
    slli a6, a6, 1
    add a4, a4, a6
    bnez a3, .Lsc_512_7681
    ret
.size pqf_dke_invntt_512_7681, .-pqf_dke_invntt_512_7681
.globl pqf_dke_ntt_512_7681_br
.type pqf_dke_ntt_512_7681_br, @function
pqf_dke_ntt_512_7681_br:
    li t1, -7679
    li t2, 7681
    mv a2, a0
    li t4, 1
    li t6, 8737
    mv a7, t6
    mv a2, a0
    li t5, 1
.Lf256_512_7681_br_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 256
    mv a4, a2
    addi a5, a2, 512
.Lf256_512_7681_br_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf256_512_7681_br_j
    addi a2, a2, 1024
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf256_512_7681_br_b
    mv a2, a0
    li t5, 2
.Lf128_512_7681_br_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 128
    mv a4, a2
    addi a5, a2, 256
.Lf128_512_7681_br_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf128_512_7681_br_j
    addi a2, a2, 512
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf128_512_7681_br_b
    mv a2, a0
    li t5, 4
.Lf64_512_7681_br_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 64
    mv a4, a2
    addi a5, a2, 128
.Lf64_512_7681_br_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf64_512_7681_br_j
    addi a2, a2, 256
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf64_512_7681_br_b
    li a3, 512
    mv a4, a0
.Lbr64_512_7681_br:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v15, (a4)
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vse16.v v15, (a4)
    slli a6, a6, 1
    add a4, a4, a6
    bnez a3, .Lbr64_512_7681_br
    mv a2, a0
    li t5, 8
.Lf32_512_7681_br_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 32
    mv a4, a2
    addi a5, a2, 64
.Lf32_512_7681_br_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf32_512_7681_br_j
    addi a2, a2, 128
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf32_512_7681_br_b
    mv a2, a0
    li t5, 16
.Lf16_512_7681_br_b:
    slli t6, t4, 1
    add t6, a1, t6
    lh t6, 0(t6)
    li a3, 16
    mv a4, a2
    addi a5, a2, 32
.Lf16_512_7681_br_j:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v8, (a4)
    vle16.v v9, (a5)
    vmul.vx v10, v9, t6
    vmulh.vx v11, v9, t6
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vse16.v v15, (a4)
    vse16.v v16, (a5)
    slli a6, a6, 1
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lf16_512_7681_br_j
    addi a2, a2, 64
    addi t4, t4, 1
    addi t5, t5, -1
    bnez t5, .Lf16_512_7681_br_b
    mv a2, a0
    li t5, 32
    li t5, 4
.Lfs8_512_7681_br_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 4
    sub a3, a3, t5
    li t6, 256
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 8
.Lfs8_512_7681_br_j:
    li t6, 32
    addi a5, a3, 16
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs8_512_7681_br_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs8_512_7681_br_c
    li a3, 512
    mv a4, a0
.Lbr8_512_7681_br:
    vsetvli a6, a3, e16, m1, ta, mu
    sub a3, a3, a6
    vle16.v v15, (a4)
    mv t0, a6
    vwmul.vx v18, v15, a7
    vsetvli t3, t0, e32, m2, ta, mu
    li t3, 33554432
    vadd.vx v18, v18, t3
    vsra.vi v18, v18, 26
    vsetvli t3, t0, e16, m1, ta, mu
    vnclip.wx v20, v18, x0
    vmul.vx v20, v20, t2
    vsub.vv v15, v15, v20
    vse16.v v15, (a4)
    slli a6, a6, 1
    add a4, a4, a6
    bnez a3, .Lbr8_512_7681_br
    mv a2, a0
    li t5, 64
    li t5, 8
.Lfs4_512_7681_br_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 8
    sub a3, a3, t5
    li t6, 128
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 4
.Lfs4_512_7681_br_j:
    li t6, 16
    addi a5, a3, 8
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs4_512_7681_br_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs4_512_7681_br_c
    mv a2, a0
    li t5, 128
    li t5, 16
.Lfs2_512_7681_br_c:
    vsetivli a6, 8, e16, m1, ta, mu
    slli t6, t4, 1
    add t6, a1, t6
    vle16.v v17, (t6)
    li a3, 16
    sub a3, a3, t5
    li t6, 64
    mul a3, a3, t6
    add a3, a2, a3
    li a4, 2
.Lfs2_512_7681_br_j:
    li t6, 8
    addi a5, a3, 4
    vlse16.v v8, (a3), t6
    vlse16.v v9, (a5), t6
    vmul.vv v10, v9, v17
    vmulh.vv v11, v9, v17
    vmul.vx v12, v10, t1
    vmul.vx v13, v12, t2
    vmulh.vx v14, v12, t2
    vmsltu.vv v0, v10, v13
    vsub.vv v12, v11, v14
    li t3, 1
    vsub.vx v12, v12, t3, v0.t
    vadd.vv v15, v8, v12
    vsub.vv v16, v8, v12
    vsse16.v v15, (a3), t6
    vsse16.v v16, (a5), t6
    addi a3, a3, 2
    addi a4, a4, -1
    bnez a4, .Lfs2_512_7681_br_j
    addi t4, t4, 8
    addi t5, t5, -1
    bnez t5, .Lfs2_512_7681_br_c
    ret
.size pqf_dke_ntt_512_7681_br, .-pqf_dke_ntt_512_7681_br
.section .note.GNU-stack,"",@progbits
