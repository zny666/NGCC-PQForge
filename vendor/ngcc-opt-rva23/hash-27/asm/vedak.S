/* Vedak SPN layers, RVV (gen_vedak.py). e8 nibble S-box, e64 row XOR
 * matrix, e64 gather + e32 vror perm. VLEN>=256. Do not edit; regenerate. */
.section .rodata
.balign 4
pqf_vk_p4:
    .byte 1,0,5,6,12,9,2,8,10,7,3,15,14,11,4,13
pqf_vk_pi:
    .quad 2,3,0,1
    .quad 1,0,3,2
    .quad 3,2,1,0
    .quad 3,2,1,0
    .quad 1,0,3,2
    .quad 0,1,2,3
    .quad 0,1,2,3
    .quad 2,3,0,1
    .quad 2,3,0,1
    .quad 0,1,2,3
pqf_vk_alpha:
    .byte 15,0,0,15,15,0,10,10,5,5
pqf_vk_shift:
    .byte 16,4,12,0,28,0,20,12,20,4
.text
.balign 4
.globl pqf_vedak_sbox
.type pqf_vedak_sbox, @function
pqf_vedak_sbox:
    la t1, pqf_vk_p4
    vsetivli zero, 16, e8, m1, ta, ma
    vle8.v v11, (t1)
    li t0, 320
    mv t2, a0
    .Lvk_s:
    vsetvli t1, t0, e8, m1, ta, ma
    sub t0, t0, t1
    vle8.v v1, (t2)
    vsrl.vi v2, v1, 4
    vand.vi v3, v1, 15
    vrgather.vv v4, v11, v2
    vrgather.vv v5, v11, v3
    vsll.vi v4, v4, 4
    vor.vv v1, v4, v5
    vse8.v v1, (t2)
    add t2, t2, t1
    bnez t0, .Lvk_s
    ret
.size pqf_vedak_sbox, .-pqf_vedak_sbox
.globl pqf_vedak_linear
.type pqf_vedak_linear, @function
pqf_vedak_linear:
    vsetivli zero, 4, e64, m1, ta, ma
    addi t1, a0, 0
    vle64.v v1, (t1)
    addi t1, a0, 32
    vle64.v v2, (t1)
    addi t1, a0, 64
    vle64.v v3, (t1)
    addi t1, a0, 96
    vle64.v v4, (t1)
    addi t1, a0, 128
    vle64.v v5, (t1)
    addi t1, a0, 160
    vle64.v v6, (t1)
    addi t1, a0, 192
    vle64.v v7, (t1)
    addi t1, a0, 224
    vle64.v v8, (t1)
    addi t1, a0, 256
    vle64.v v9, (t1)
    addi t1, a0, 288
    vle64.v v10, (t1)
    vmv.v.v v11, v1
    vxor.vv v11, v11, v3
    vxor.vv v11, v11, v7
    vxor.vv v11, v11, v8
    vxor.vv v11, v11, v9
    vmv.v.v v12, v3
    vxor.vv v12, v12, v5
    vxor.vv v12, v12, v6
    vxor.vv v12, v12, v9
    vxor.vv v12, v12, v10
    vmv.v.v v13, v1
    vxor.vv v13, v13, v4
    vxor.vv v13, v13, v6
    vxor.vv v13, v13, v7
    vxor.vv v13, v13, v10
    vmv.v.v v14, v2
    vxor.vv v14, v14, v5
    vxor.vv v14, v14, v6
    vxor.vv v14, v14, v7
    vxor.vv v14, v14, v8
    vmv.v.v v15, v2
    vxor.vv v15, v15, v4
    vxor.vv v15, v15, v8
    vxor.vv v15, v15, v9
    vxor.vv v15, v15, v10
    vmv.v.v v16, v1
    vxor.vv v16, v16, v2
    vxor.vv v16, v16, v3
    vxor.vv v16, v16, v6
    vxor.vv v16, v16, v8
    vxor.vv v16, v16, v10
    vmv.v.v v17, v1
    vxor.vv v17, v17, v4
    vxor.vv v17, v17, v5
    vxor.vv v17, v17, v6
    vxor.vv v17, v17, v8
    vxor.vv v17, v17, v9
    vmv.v.v v18, v3
    vxor.vv v18, v18, v4
    vxor.vv v18, v18, v5
    vxor.vv v18, v18, v7
    vxor.vv v18, v18, v8
    vxor.vv v18, v18, v10
    vmv.v.v v19, v2
    vxor.vv v19, v19, v3
    vxor.vv v19, v19, v4
    vxor.vv v19, v19, v6
    vxor.vv v19, v19, v7
    vxor.vv v19, v19, v9
    vmv.v.v v20, v1
    vxor.vv v20, v20, v2
    vxor.vv v20, v20, v5
    vxor.vv v20, v20, v7
    vxor.vv v20, v20, v9
    vxor.vv v20, v20, v10
    addi t1, a0, 0
    vse64.v v11, (t1)
    addi t1, a0, 32
    vse64.v v12, (t1)
    addi t1, a0, 64
    vse64.v v13, (t1)
    addi t1, a0, 96
    vse64.v v14, (t1)
    addi t1, a0, 128
    vse64.v v15, (t1)
    addi t1, a0, 160
    vse64.v v16, (t1)
    addi t1, a0, 192
    vse64.v v17, (t1)
    addi t1, a0, 224
    vse64.v v18, (t1)
    addi t1, a0, 256
    vse64.v v19, (t1)
    addi t1, a0, 288
    vse64.v v20, (t1)
    ret
.size pqf_vedak_linear, .-pqf_vedak_linear
.globl pqf_vedak_perm
.type pqf_vedak_perm, @function
pqf_vedak_perm:
    la t3, pqf_vk_pi
    la t4, pqf_vk_alpha
    la t5, pqf_vk_shift
    li t6, 0
    .Lvk_p:
    vsetivli zero, 4, e64, m1, ta, ma
    slli t1, t6, 5
    add t1, a0, t1
    vle64.v v1, (t1)
    slli t2, t6, 5
    add t2, t3, t2
    vle64.v v2, (t2)
    vrgather.vv v3, v1, v2
    vmv.v.v v4, v3
    lbu t2, (t4)
    vmv.s.x v0, t2
    li t2, 32
    vsetivli zero, 4, e64, m1, tu, mu
    vror.vx v4, v3, t2, v0.t
    vsetivli zero, 4, e64, m1, ta, ma
    lbu t2, (t5)
    vsetivli zero, 8, e32, m1, ta, ma
    vror.vx v4, v4, t2
    vsetivli zero, 4, e64, m1, ta, ma
    slli t1, t6, 5
    add t1, a0, t1
    vse64.v v4, (t1)
    addi t4, t4, 1
    addi t5, t5, 1
    addi t6, t6, 1
    li t2, 10
    blt t6, t2, .Lvk_p
    ret
.size pqf_vedak_perm, .-pqf_vedak_perm
.section .note.GNU-stack,"",@progbits
