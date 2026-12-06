/* Aigis-Sig+ 512-point NTT/invNTT, RVV SEW=32 (generated).
 * q=4171777, QINV=503339009. Montgomery: vwmul pairs + unsigned borrow
 * on high halves, exact reference int64 semantics. VLEN-agnostic. */
.text
.balign 4
.globl pqf_rvv_ntt512
.type pqf_rvv_ntt512, @function
pqf_rvv_ntt512:
    li t0, 503339009
    li t1, 4171777
    # ct len=256 kbase=1 blocks=1
    li t3, 1
    li t4, 1
.Lc256_b:
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    li a3, 256
    mv a4, a0
    addi a5, a0, 1024
.Lc256_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vmul.vx v24, v9, t5
    vmulh.vx v25, v9, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vse32.v v11, (a4)
    vse32.v v12, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lc256_j
    li t6, 2048
    add a0, a0, t6
    addi t3, t3, 1
    addi t4, t4, -1
    bnez t4, .Lc256_b
    addi a0, a0, -2048
    # ct len=128 kbase=2 blocks=2
    li t3, 2
    li t4, 2
.Lc128_b:
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    li a3, 128
    mv a4, a0
    addi a5, a0, 512
.Lc128_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vmul.vx v24, v9, t5
    vmulh.vx v25, v9, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vse32.v v11, (a4)
    vse32.v v12, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lc128_j
    li t6, 1024
    add a0, a0, t6
    addi t3, t3, 1
    addi t4, t4, -1
    bnez t4, .Lc128_b
    addi a0, a0, -2048
    # ct len=64 kbase=4 blocks=4
    li t3, 4
    li t4, 4
.Lc64_b:
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    li a3, 64
    mv a4, a0
    addi a5, a0, 256
.Lc64_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vmul.vx v24, v9, t5
    vmulh.vx v25, v9, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vse32.v v11, (a4)
    vse32.v v12, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lc64_j
    li t6, 512
    add a0, a0, t6
    addi t3, t3, 1
    addi t4, t4, -1
    bnez t4, .Lc64_b
    addi a0, a0, -2048
    # ct len=32 kbase=8 blocks=8
    li t3, 8
    li t4, 8
.Lc32_b:
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    li a3, 32
    mv a4, a0
    addi a5, a0, 128
.Lc32_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vmul.vx v24, v9, t5
    vmulh.vx v25, v9, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vse32.v v11, (a4)
    vse32.v v12, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lc32_j
    li t6, 256
    add a0, a0, t6
    addi t3, t3, 1
    addi t4, t4, -1
    bnez t4, .Lc32_b
    addi a0, a0, -2048
    # ct len=16 kbase=16 blocks=16
    li t3, 16
    li t4, 16
.Lc16_b:
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    li a3, 16
    mv a4, a0
    addi a5, a0, 64
.Lc16_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vmul.vx v24, v9, t5
    vmulh.vx v25, v9, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vse32.v v11, (a4)
    vse32.v v12, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lc16_j
    li t6, 128
    add a0, a0, t6
    addi t3, t3, 1
    addi t4, t4, -1
    bnez t4, .Lc16_b
    addi a0, a0, -2048
    # ct len=8 kbase=32 blocks=32
    li t3, 32
    li t4, 32
.Lc8_b:
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    li a3, 8
    mv a4, a0
    addi a5, a0, 32
.Lc8_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vmul.vx v24, v9, t5
    vmulh.vx v25, v9, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vse32.v v11, (a4)
    vse32.v v12, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lc8_j
    li t6, 64
    add a0, a0, t6
    addi t3, t3, 1
    addi t4, t4, -1
    bnez t4, .Lc8_b
    addi a0, a0, -2048
    # ct small len=4 kbase=64 blocks=64
    li t3, 64
    li a4, 8
    mv a2, a0
.Lcs4_c:
    vsetivli a6, 8, e32, m1, ta, mu
    slli t5, t3, 2
    add t5, a1, t5
    vle32.v v17, (t5)
    mv a3, a2
    li t4, 4
.Lcs4_j:
    li t6, 32
    addi a5, a3, 16
    vlse32.v v8, (a3), t6
    vlse32.v v9, (a5), t6
    vmul.vv v24, v9, v17
    vmulh.vv v25, v9, v17
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vsse32.v v11, (a3), t6
    vsse32.v v12, (a5), t6
    addi a3, a3, 4
    addi t4, t4, -1
    bnez t4, .Lcs4_j
    addi a2, a2, 256
    addi t3, t3, 8
    addi a4, a4, -1
    bnez a4, .Lcs4_c
    # ct small len=2 kbase=128 blocks=128
    li t3, 128
    li a4, 16
    mv a2, a0
.Lcs2_c:
    vsetivli a6, 8, e32, m1, ta, mu
    slli t5, t3, 2
    add t5, a1, t5
    vle32.v v17, (t5)
    mv a3, a2
    li t4, 2
.Lcs2_j:
    li t6, 16
    addi a5, a3, 8
    vlse32.v v8, (a3), t6
    vlse32.v v9, (a5), t6
    vmul.vv v24, v9, v17
    vmulh.vv v25, v9, v17
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vsse32.v v11, (a3), t6
    vsse32.v v12, (a5), t6
    addi a3, a3, 4
    addi t4, t4, -1
    bnez t4, .Lcs2_j
    addi a2, a2, 128
    addi t3, t3, 8
    addi a4, a4, -1
    bnez a4, .Lcs2_c
    # ct small len=1 kbase=256 blocks=256
    li t3, 256
    li a4, 32
    mv a2, a0
.Lcs1_c:
    vsetivli a6, 8, e32, m1, ta, mu
    slli t5, t3, 2
    add t5, a1, t5
    vle32.v v17, (t5)
    mv a3, a2
    li t4, 1
.Lcs1_j:
    li t6, 8
    addi a5, a3, 4
    vlse32.v v8, (a3), t6
    vlse32.v v9, (a5), t6
    vmul.vv v24, v9, v17
    vmulh.vv v25, v9, v17
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v10, v25, v29
    li t2, 1
    vsub.vx v10, v10, t2, v0.t
    vadd.vv v11, v8, v10
    vsub.vv v12, v8, v10
    vsse32.v v11, (a3), t6
    vsse32.v v12, (a5), t6
    addi a3, a3, 4
    addi t4, t4, -1
    bnez t4, .Lcs1_j
    addi a2, a2, 64
    addi t3, t3, 8
    addi a4, a4, -1
    bnez a4, .Lcs1_c
    ret
.size pqf_rvv_ntt512, .-pqf_rvv_ntt512
.globl pqf_rvv_invntt512
.type pqf_rvv_invntt512, @function
pqf_rvv_invntt512:
    li t0, 503339009
    li t1, 4171777
    addi sp, sp, -16
    sd a2, 0(sp)
    # gs small len=1 kstart=512 blocks=256
    li t3, 512
    li a4, 32
    mv a2, a0
.Lgs1_c:
    vsetivli a6, 8, e32, m1, ta, mu
    addi t5, t3, -8
    slli t5, t5, 2
    add t5, a1, t5
    vle32.v v17, (t5)
    vid.v v18
    vrsub.vi v18, v18, 7
    vrgather.vv v19, v17, v18
    vneg.v v17, v19
    mv a3, a2
    li t4, 1
.Lgs1_j:
    li t6, 8
    addi a5, a3, 4
    vlse32.v v8, (a3), t6
    vlse32.v v9, (a5), t6
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vv v24, v11, v17
    vmulh.vv v25, v11, v17
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vsse32.v v10, (a3), t6
    vsse32.v v11, (a5), t6
    addi a3, a3, 4
    addi t4, t4, -1
    bnez t4, .Lgs1_j
    addi a2, a2, 64
    addi t3, t3, -8
    addi a4, a4, -1
    bnez a4, .Lgs1_c
    # gs small len=2 kstart=256 blocks=128
    li t3, 256
    li a4, 16
    mv a2, a0
.Lgs2_c:
    vsetivli a6, 8, e32, m1, ta, mu
    addi t5, t3, -8
    slli t5, t5, 2
    add t5, a1, t5
    vle32.v v17, (t5)
    vid.v v18
    vrsub.vi v18, v18, 7
    vrgather.vv v19, v17, v18
    vneg.v v17, v19
    mv a3, a2
    li t4, 2
.Lgs2_j:
    li t6, 16
    addi a5, a3, 8
    vlse32.v v8, (a3), t6
    vlse32.v v9, (a5), t6
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vv v24, v11, v17
    vmulh.vv v25, v11, v17
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vsse32.v v10, (a3), t6
    vsse32.v v11, (a5), t6
    addi a3, a3, 4
    addi t4, t4, -1
    bnez t4, .Lgs2_j
    addi a2, a2, 128
    addi t3, t3, -8
    addi a4, a4, -1
    bnez a4, .Lgs2_c
    # gs small len=4 kstart=128 blocks=64
    li t3, 128
    li a4, 8
    mv a2, a0
.Lgs4_c:
    vsetivli a6, 8, e32, m1, ta, mu
    addi t5, t3, -8
    slli t5, t5, 2
    add t5, a1, t5
    vle32.v v17, (t5)
    vid.v v18
    vrsub.vi v18, v18, 7
    vrgather.vv v19, v17, v18
    vneg.v v17, v19
    mv a3, a2
    li t4, 4
.Lgs4_j:
    li t6, 32
    addi a5, a3, 16
    vlse32.v v8, (a3), t6
    vlse32.v v9, (a5), t6
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vv v24, v11, v17
    vmulh.vv v25, v11, v17
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vsse32.v v10, (a3), t6
    vsse32.v v11, (a5), t6
    addi a3, a3, 4
    addi t4, t4, -1
    bnez t4, .Lgs4_j
    addi a2, a2, 256
    addi t3, t3, -8
    addi a4, a4, -1
    bnez a4, .Lgs4_c
    # gs len=8 kstart=64 blocks=32
    li t3, 64
    li t4, 32
.Lg8_b:
    addi t3, t3, -1
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    neg t5, t5
    li a3, 8
    mv a4, a0
    addi a5, a0, 32
.Lg8_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vx v24, v11, t5
    vmulh.vx v25, v11, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vse32.v v10, (a4)
    vse32.v v11, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lg8_j
    li t6, 64
    add a0, a0, t6
    addi t4, t4, -1
    bnez t4, .Lg8_b
    addi a0, a0, -2048
    # gs len=16 kstart=32 blocks=16
    li t3, 32
    li t4, 16
.Lg16_b:
    addi t3, t3, -1
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    neg t5, t5
    li a3, 16
    mv a4, a0
    addi a5, a0, 64
.Lg16_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vx v24, v11, t5
    vmulh.vx v25, v11, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vse32.v v10, (a4)
    vse32.v v11, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lg16_j
    li t6, 128
    add a0, a0, t6
    addi t4, t4, -1
    bnez t4, .Lg16_b
    addi a0, a0, -2048
    # gs len=32 kstart=16 blocks=8
    li t3, 16
    li t4, 8
.Lg32_b:
    addi t3, t3, -1
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    neg t5, t5
    li a3, 32
    mv a4, a0
    addi a5, a0, 128
.Lg32_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vx v24, v11, t5
    vmulh.vx v25, v11, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vse32.v v10, (a4)
    vse32.v v11, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lg32_j
    li t6, 256
    add a0, a0, t6
    addi t4, t4, -1
    bnez t4, .Lg32_b
    addi a0, a0, -2048
    # gs len=64 kstart=8 blocks=4
    li t3, 8
    li t4, 4
.Lg64_b:
    addi t3, t3, -1
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    neg t5, t5
    li a3, 64
    mv a4, a0
    addi a5, a0, 256
.Lg64_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vx v24, v11, t5
    vmulh.vx v25, v11, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vse32.v v10, (a4)
    vse32.v v11, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lg64_j
    li t6, 512
    add a0, a0, t6
    addi t4, t4, -1
    bnez t4, .Lg64_b
    addi a0, a0, -2048
    # gs len=128 kstart=4 blocks=2
    li t3, 4
    li t4, 2
.Lg128_b:
    addi t3, t3, -1
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    neg t5, t5
    li a3, 128
    mv a4, a0
    addi a5, a0, 512
.Lg128_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vx v24, v11, t5
    vmulh.vx v25, v11, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vse32.v v10, (a4)
    vse32.v v11, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lg128_j
    li t6, 1024
    add a0, a0, t6
    addi t4, t4, -1
    bnez t4, .Lg128_b
    addi a0, a0, -2048
    # gs len=256 kstart=2 blocks=1
    li t3, 2
    li t4, 1
.Lg256_b:
    addi t3, t3, -1
    slli t5, t3, 2
    add t5, a1, t5
    lw t5, 0(t5)
    neg t5, t5
    li a3, 256
    mv a4, a0
    addi a5, a0, 1024
.Lg256_j:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vle32.v v9, (a5)
    vadd.vv v10, v8, v9
    vsub.vv v11, v8, v9
    vmul.vx v24, v11, t5
    vmulh.vx v25, v11, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v11, v25, v29
    li t2, 1
    vsub.vx v11, v11, t2, v0.t
    vse32.v v10, (a4)
    vse32.v v11, (a5)
    slli a6, a6, 2
    add a4, a4, a6
    add a5, a5, a6
    bnez a3, .Lg256_j
    li t6, 2048
    add a0, a0, t6
    addi t4, t4, -1
    bnez t4, .Lg256_b
    addi a0, a0, -2048
    ld t5, 0(sp)
    addi sp, sp, 16
    li a3, 512
    mv a4, a0
.Lscale:
    vsetvli a6, a3, e32, m1, ta, mu
    sub a3, a3, a6
    vle32.v v8, (a4)
    vmul.vx v24, v8, t5
    vmulh.vx v25, v8, t5
    vmul.vx v26, v24, t0
    vmul.vx v28, v26, t1
    vmulh.vx v29, v26, t1
    vmsltu.vv v0, v24, v28
    vsub.vv v8, v25, v29
    li t2, 1
    vsub.vx v8, v8, t2, v0.t
    vse32.v v8, (a4)
    slli a6, a6, 2
    add a4, a4, a6
    bnez a3, .Lscale
    ret
.size pqf_rvv_invntt512, .-pqf_rvv_invntt512
.section .note.GNU-stack,"",@progbits
