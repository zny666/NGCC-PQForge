/* QuantaSylva RVV kernels (generated). ARX quarter-round + plane vrgather. */
.text
.balign 4
.globl pqf_qsh_galong64
.type pqf_qsh_galong64, @function
pqf_qsh_galong64:
    vsetivli zero, 16, e64, m4, ta, ma
    beqz a1, .Lax0_64
    li t0, 32
    addi t1, a0, 0
    vlse64.v v8, (t1), t0
    addi t1, a0, 8
    vlse64.v v12, (t1), t0
    addi t1, a0, 16
    vlse64.v v16, (t1), t0
    addi t1, a0, 24
    vlse64.v v20, (t1), t0
    vror.vi v24, v12, 63
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 32
    vror.vi v24, v20, 33
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 36
    vmv.v.v v24, v12
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 48
    vror.vi v24, v20, 48
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 49
    addi t1, a0, 0
    vsse64.v v8, (t1), t0
    addi t1, a0, 8
    vsse64.v v12, (t1), t0
    addi t1, a0, 16
    vsse64.v v16, (t1), t0
    addi t1, a0, 24
    vsse64.v v20, (t1), t0
    ret
    .Lax0_64:
    addi t1, a0, 0
    vle64.v v8, (t1)
    addi t1, a0, 128
    vle64.v v12, (t1)
    addi t1, a0, 256
    vle64.v v16, (t1)
    addi t1, a0, 384
    vle64.v v20, (t1)
    vror.vi v24, v12, 63
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 32
    vror.vi v24, v20, 33
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 36
    vmv.v.v v24, v12
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 48
    vror.vi v24, v20, 48
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 49
    addi t1, a0, 0
    vse64.v v8, (t1)
    addi t1, a0, 128
    vse64.v v12, (t1)
    addi t1, a0, 256
    vse64.v v16, (t1)
    addi t1, a0, 384
    vse64.v v20, (t1)
    ret
.size pqf_qsh_galong64, .-pqf_qsh_galong64
.globl pqf_qsh_galong32
.type pqf_qsh_galong32, @function
pqf_qsh_galong32:
    vsetivli zero, 16, e64, m4, ta, ma
    beqz a1, .Lax0_32
    li t0, 32
    addi t1, a0, 0
    vlse64.v v8, (t1), t0
    addi t1, a0, 8
    vlse64.v v12, (t1), t0
    addi t1, a0, 16
    vlse64.v v16, (t1), t0
    addi t1, a0, 24
    vlse64.v v20, (t1), t0
    li t2, 0xffffffff
    vmv.v.x v28, t2
    vsll.vi v4, v12, 1
    vsrl.vi v24, v12, 31
    vor.vv v24, v24, v4
    vand.vv v24, v24, v28
    vadd.vv v8, v8, v24
    vand.vv v8, v8, v28
    vxor.vv v20, v20, v8
    vsll.vi v4, v20, 16
    vsrl.vi v20, v20, 16
    vor.vv v20, v20, v4
    vand.vv v20, v20, v28
    vsll.vi v4, v20, 15
    vsrl.vi v24, v20, 17
    vor.vv v24, v24, v4
    vand.vv v24, v24, v28
    vadd.vv v16, v16, v24
    vand.vv v16, v16, v28
    vxor.vv v12, v12, v16
    vsll.vi v4, v12, 12
    vsrl.vi v12, v12, 20
    vor.vv v12, v12, v4
    vand.vv v12, v12, v28
    vmv.v.v v24, v12
    vand.vv v24, v24, v28
    vadd.vv v8, v8, v24
    vand.vv v8, v8, v28
    vxor.vv v20, v20, v8
    vsll.vi v4, v20, 8
    vsrl.vi v20, v20, 24
    vor.vv v20, v20, v4
    vand.vv v20, v20, v28
    vsll.vi v4, v20, 8
    vsrl.vi v24, v20, 24
    vor.vv v24, v24, v4
    vand.vv v24, v24, v28
    vadd.vv v16, v16, v24
    vand.vv v16, v16, v28
    vxor.vv v12, v12, v16
    vsll.vi v4, v12, 7
    vsrl.vi v12, v12, 25
    vor.vv v12, v12, v4
    vand.vv v12, v12, v28
    addi t1, a0, 0
    vsse64.v v8, (t1), t0
    addi t1, a0, 8
    vsse64.v v12, (t1), t0
    addi t1, a0, 16
    vsse64.v v16, (t1), t0
    addi t1, a0, 24
    vsse64.v v20, (t1), t0
    ret
    .Lax0_32:
    addi t1, a0, 0
    vle64.v v8, (t1)
    addi t1, a0, 128
    vle64.v v12, (t1)
    addi t1, a0, 256
    vle64.v v16, (t1)
    addi t1, a0, 384
    vle64.v v20, (t1)
    li t2, 0xffffffff
    vmv.v.x v28, t2
    vsll.vi v4, v12, 1
    vsrl.vi v24, v12, 31
    vor.vv v24, v24, v4
    vand.vv v24, v24, v28
    vadd.vv v8, v8, v24
    vand.vv v8, v8, v28
    vxor.vv v20, v20, v8
    vsll.vi v4, v20, 16
    vsrl.vi v20, v20, 16
    vor.vv v20, v20, v4
    vand.vv v20, v20, v28
    vsll.vi v4, v20, 15
    vsrl.vi v24, v20, 17
    vor.vv v24, v24, v4
    vand.vv v24, v24, v28
    vadd.vv v16, v16, v24
    vand.vv v16, v16, v28
    vxor.vv v12, v12, v16
    vsll.vi v4, v12, 12
    vsrl.vi v12, v12, 20
    vor.vv v12, v12, v4
    vand.vv v12, v12, v28
    vmv.v.v v24, v12
    vand.vv v24, v24, v28
    vadd.vv v8, v8, v24
    vand.vv v8, v8, v28
    vxor.vv v20, v20, v8
    vsll.vi v4, v20, 8
    vsrl.vi v20, v20, 24
    vor.vv v20, v20, v4
    vand.vv v20, v20, v28
    vsll.vi v4, v20, 8
    vsrl.vi v24, v20, 24
    vor.vv v24, v24, v4
    vand.vv v24, v24, v28
    vadd.vv v16, v16, v24
    vand.vv v16, v16, v28
    vxor.vv v12, v12, v16
    vsll.vi v4, v12, 7
    vsrl.vi v12, v12, 25
    vor.vv v12, v12, v4
    vand.vv v12, v12, v28
    addi t1, a0, 0
    vse64.v v8, (t1)
    addi t1, a0, 128
    vse64.v v12, (t1)
    addi t1, a0, 256
    vse64.v v16, (t1)
    addi t1, a0, 384
    vse64.v v20, (t1)
    ret
.size pqf_qsh_galong32, .-pqf_qsh_galong32
.globl pqf_qsh_plane
.type pqf_qsh_plane, @function
pqf_qsh_plane:
    /* a0=s, a1=dir, a2=plane, a3=index table (uint64[64]) */
    /* e64 m8 VLMAX=32 at VLEN=256; the plane permutation preserves the
     * low/high 32-word halves, so gather each half separately. */
    li t0, 32
    vsetvli zero, t0, e64, m8, ta, ma
    vle64.v v16, (a0)
    vle64.v v24, (a3)
    vrgather.vv v8, v16, v24
    vse64.v v8, (a0)
    addi t1, a0, 256
    addi t2, a3, 256
    vle64.v v16, (t1)
    vle64.v v24, (t2)
    li t3, 32
    vsub.vx v24, v24, t3
    vrgather.vv v8, v16, v24
    vse64.v v8, (t1)
    ret
.size pqf_qsh_plane, .-pqf_qsh_plane
.section .note.GNU-stack,"",@progbits
