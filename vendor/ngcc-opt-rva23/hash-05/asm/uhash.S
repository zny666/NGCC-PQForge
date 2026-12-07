/* uHash RoundFunction + NibblePermuitation, RVV e8 m1 (gen_uhash.py).
 * Nibble-wise S-box (P4), byte-gather ROL32_4/8/20, composite-index nibble perm.
 * VLEN-agnostic for VLEN>=256 (32-byte state in m1). Do not edit; regenerate. */
.section .rodata
.balign 4
pqf_uh_p4:
    .byte 3,0,6,2,5,4,15,14,10,8,7,9,1,12,13,11
pqf_uh_idx8:
    .byte 1,2,3,0,5,6,7,4,9,10,11,8,13,14,15,12
pqf_uh_idx16:
    .byte 2,3,0,1,6,7,4,5,10,11,8,9,14,15,12,13
pqf_uh_idx3:
    .byte 3,0,1,2,7,4,5,6,11,8,9,10,15,12,13,14
pqf_uh_ie_pl:
    .byte 14,8,15,30,29,12,28,26,17,2,7,19,6,21,20,3
pqf_uh_io_pl:
    .byte 9,13,11,27,24,31,25,10,5,23,18,22,0,16,1,4
pqf_uh_ie_pr:
    .byte 0,16,21,22,5,3,17,20,11,29,12,10,30,8,28,13
pqf_uh_io_pr:
    .byte 1,6,4,19,2,18,7,23,9,27,31,14,24,25,15,26
pqf_uh_ie_f:
    .byte 21,7,20,6,2,19,23,18,8,29,31,10,27,28,12,14
pqf_uh_io_f:
    .byte 17,1,5,0,22,4,3,16,25,11,13,15,30,9,26,24
pqf_uh_ie_g:
    .byte 27,31,0,26,22,7,6,11,24,4,29,3,28,25,19,13
pqf_uh_io_g:
    .byte 17,1,10,23,30,15,14,16,12,18,8,21,9,5,20,2
.text
.balign 4
.globl pqf_uhash_round
.type pqf_uhash_round, @function
pqf_uhash_round:
    vsetivli zero, 16, e8, m1, ta, ma
    la t1, pqf_uh_p4
    vle8.v v7, (t1)
    la t1, pqf_uh_idx8
    vle8.v v13, (t1)
    la t1, pqf_uh_idx16
    vle8.v v14, (t1)
    la t1, pqf_uh_idx3
    vle8.v v15, (t1)
    li t0, 32
    vsetvli zero, t0, e8, m1, ta, ma
    vle8.v v1, (a0)
    vle8.v v2, (a2)
    vxor.vv v1, v1, v2
    vsrl.vi v3, v1, 4
    vand.vi v4, v1, 15
    vrgather.vv v5, v7, v3
    vrgather.vv v6, v7, v4
    vsll.vi v5, v5, 4
    vor.vv v1, v5, v6
    vsetivli zero, 16, e8, m1, ta, ma
    vmv.v.v v8, v1
    vslidedown.vi v9, v1, 16
    vxor.vv v9, v8, v9
    vrgather.vv v10, v9, v13
    vsll.vi v11, v9, 4
    vsrl.vi v10, v10, 4
    vor.vv v10, v11, v10
    vxor.vv v8, v8, v10
    vrgather.vv v10, v8, v13
    vxor.vv v9, v9, v10
    vrgather.vv v10, v9, v13
    vxor.vv v8, v8, v10
    vrgather.vv v11, v8, v14
    vrgather.vv v12, v8, v15
    vsll.vi v11, v11, 4
    vsrl.vi v12, v12, 4
    vor.vv v10, v11, v12
    vxor.vv v9, v9, v10
    vxor.vv v8, v8, v9
    vsrl.vi v3, v8, 4
    vand.vi v4, v8, 15
    li t0, 32
    vsetvli zero, t0, e8, m1, ta, ma
    vmv.v.v v16, v3
    vslideup.vi v16, v4, 16
    vsetivli zero, 16, e8, m1, ta, ma
    la t1, pqf_uh_ie_pl
    vle8.v v19, (t1)
    la t1, pqf_uh_io_pl
    vle8.v v20, (t1)
    vrgather.vv v17, v16, v19
    vrgather.vv v18, v16, v20
    vsll.vi v17, v17, 4
    vor.vv v21, v17, v18
    vsrl.vi v3, v9, 4
    vand.vi v4, v9, 15
    li t0, 32
    vsetvli zero, t0, e8, m1, ta, ma
    vmv.v.v v16, v3
    vslideup.vi v16, v4, 16
    vsetivli zero, 16, e8, m1, ta, ma
    la t1, pqf_uh_ie_pr
    vle8.v v19, (t1)
    la t1, pqf_uh_io_pr
    vle8.v v20, (t1)
    vrgather.vv v17, v16, v19
    vrgather.vv v18, v16, v20
    vsll.vi v17, v17, 4
    vor.vv v22, v17, v18
    vsetivli zero, 16, e8, m1, ta, ma
    vse8.v v21, (a1)
    addi t1, a1, 16
    vse8.v v22, (t1)
    ret
.size pqf_uhash_round, .-pqf_uhash_round
.globl pqf_uhash_nibperm_f
.type pqf_uhash_nibperm_f, @function
pqf_uhash_nibperm_f:
    vsetivli zero, 16, e8, m1, ta, ma
    vle8.v v8, (a0)
    vsrl.vi v3, v8, 4
    vand.vi v4, v8, 15
    li t0, 32
    vsetvli zero, t0, e8, m1, ta, ma
    vmv.v.v v16, v3
    vslideup.vi v16, v4, 16
    vsetivli zero, 16, e8, m1, ta, ma
    la t1, pqf_uh_ie_f
    vle8.v v19, (t1)
    la t1, pqf_uh_io_f
    vle8.v v20, (t1)
    vrgather.vv v17, v16, v19
    vrgather.vv v18, v16, v20
    vsll.vi v17, v17, 4
    vor.vv v17, v17, v18
    vse8.v v17, (a1)
    ret
.size pqf_uhash_nibperm_f, .-pqf_uhash_nibperm_f
.globl pqf_uhash_nibperm_g
.type pqf_uhash_nibperm_g, @function
pqf_uhash_nibperm_g:
    vsetivli zero, 16, e8, m1, ta, ma
    vle8.v v8, (a0)
    vsrl.vi v3, v8, 4
    vand.vi v4, v8, 15
    li t0, 32
    vsetvli zero, t0, e8, m1, ta, ma
    vmv.v.v v16, v3
    vslideup.vi v16, v4, 16
    vsetivli zero, 16, e8, m1, ta, ma
    la t1, pqf_uh_ie_g
    vle8.v v19, (t1)
    la t1, pqf_uh_io_g
    vle8.v v20, (t1)
    vrgather.vv v17, v16, v19
    vrgather.vv v18, v16, v20
    vsll.vi v17, v17, 4
    vor.vv v17, v17, v18
    vse8.v v17, (a1)
    ret
.size pqf_uhash_nibperm_g, .-pqf_uhash_nibperm_g
.section .note.GNU-stack,"",@progbits
