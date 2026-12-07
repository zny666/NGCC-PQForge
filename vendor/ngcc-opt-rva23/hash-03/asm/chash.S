/* C Hash BigU-1536 round, RVV e8 (generated). a0=s[384], a1=round r. */
.text
.balign 4
.globl pqf_chash_round
.type pqf_chash_round, @function
pqf_chash_round:
    vsetivli zero, 16, e8, m4, ta, ma
    la t0, .Lsbox
    vle8.v v4, (t0)
    li t3, 384
    mv t4, a0
    .Lsb1:
    vsetvli t5, t3, e8, m4, ta, ma
    sub t3, t3, t5
    vle8.v v8, (t4)
    vrgather.vv v16, v4, v8
    vse8.v v16, (t4)
    add t4, t4, t5
    bnez t3, .Lsb1
    li t0, 64
    vsetvli zero, t0, e8, m2, ta, ma
    addi t0, a0, 192
    addi t1, a0, 128
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 256
    addi t1, a0, 0
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 320
    addi t1, a0, 64
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 0
    addi t1, a0, 192
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 64
    addi t1, a0, 256
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 128
    addi t1, a0, 320
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 192
    addi t1, a0, 64
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 256
    addi t1, a0, 128
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 320
    addi t1, a0, 0
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v8, v8, v10
    vse8.v v8, (t0)
    addi t0, a0, 0
    vle8.v v8, (t0)
    li t1, 12
    vxor.vx v8, v8, t1
    vse8.v v8, (t0)
    addi t0, a0, 64
    vle8.v v8, (t0)
    li t1, 9
    vxor.vx v8, v8, t1
    vse8.v v8, (t0)
    addi t0, a0, 128
    vle8.v v8, (t0)
    li t1, 0
    vxor.vx v8, v8, t1
    vse8.v v8, (t0)
    addi t0, a0, 192
    vle8.v v8, (t0)
    li t1, 8
    vxor.vx v8, v8, t1
    vse8.v v8, (t0)
    addi t0, a0, 256
    vle8.v v8, (t0)
    li t1, 11
    vxor.vx v8, v8, t1
    vse8.v v8, (t0)
    addi t0, a0, 320
    vle8.v v8, (t0)
    li t1, 2
    vxor.vx v8, v8, t1
    vse8.v v8, (t0)
    li t3, 384
    mv t4, a0
    .Lsb2:
    vsetvli t5, t3, e8, m4, ta, ma
    sub t3, t3, t5
    vle8.v v8, (t4)
    vrgather.vv v16, v4, v8
    vse8.v v16, (t4)
    add t4, t4, t5
    bnez t3, .Lsb2
    li t0, 32
    vsetvli zero, t0, e8, m1, ta, ma
    addi t0, a0, 0
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot15
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 0
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot7
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 0
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot23
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 0
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot16
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 64
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot15
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 64
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot7
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 64
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot23
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 64
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot16
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 128
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot15
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 128
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot7
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 128
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot23
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 128
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot16
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 192
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot15
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 192
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot7
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 192
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot23
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 192
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot16
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 256
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot15
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 256
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot7
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 256
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot23
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 256
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot16
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 320
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot15
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 320
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot7
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 320
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot23
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    addi t0, a0, 320
    addi t1, t0, 32
    vle8.v v8, (t0)
    vle8.v v10, (t1)
    vxor.vv v12, v8, v10
    la t2, .Lrot16
    vle8.v v13, (t2)
    vrgather.vv v14, v12, v13
    vxor.vv v8, v8, v14
    vse8.v v8, (t0)
    vxor.vv v10, v10, v14
    la t2, .Lrot31
    vle8.v v13, (t2)
    vrgather.vv v16, v10, v13
    vse8.v v16, (t1)
    la t0, .Lrc
    slli t1, a1, 2
    add t0, t0, t1
    lw t2, 0(t0)
    li t3, 0
    .Lrc_loop:
    li t4, 28
    slli t5, t3, 2
    sub t4, t4, t5
    srl t5, t2, t4
    andi t5, t5, 15
    add t6, a0, t3
    lbu t1, 0(t6)
    xor t1, t1, t5
    sb t1, 0(t6)
    addi t3, t3, 1
    li t4, 8
    blt t3, t4, .Lrc_loop
    ret
.size pqf_chash_round, .-pqf_chash_round
.section .rodata
.balign 8
.Lsbox: .byte 1,4,0,12,3,2,5,11,10,8,6,15,7,9,13,14
.Lrot15: .byte 15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14
.Lrot7: .byte 7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,0,1,2,3,4,5,6
.Lrot23: .byte 23,24,25,26,27,28,29,30,31,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22
.Lrot16: .byte 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
.Lrot31: .byte 31,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30
.Lrc: .word 0x243F6A88,0x85A308D3,0x13198A2E,0x03707344,0xA4093822,0x299F31D0,0x082EFA98,0xEC4E6C89,0x452821E6,0x38D01377,0xBE5466CF,0x34E90C6C,0xC0AC29B7,0xC97C50DD,0x3F84D5B5,0xB5470917,0x9216D5D9,0x8979FB1B,0xD1310BA6,0x98DFB5AC,0x2FFD72DB,0xD01ADFB7,0xB8E1AFED,0x6A267E96,0xBA7C9045,0xF12C7F99,0x24A19947,0xB3916CF7
.section .note.GNU-stack,"",@progbits
