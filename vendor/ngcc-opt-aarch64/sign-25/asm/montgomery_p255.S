#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_mont_p255)
SYM(pqf_mont_p255):
    stp x19, x20, [sp, #-16]!
    ldp x3, x4, [x1, #0]
    ldp x7, x8, [x2, #0]
    ldp x5, x6, [x1, #16]
    ldp x9, x10, [x2, #16]
#if defined(__APPLE__)
    adrp x19, SYM(pqf_p255_constants)@PAGE
    add x19, x19, SYM(pqf_p255_constants)@PAGEOFF
#else
    adrp x19, SYM(pqf_p255_constants)
    add x19, x19, :lo12:SYM(pqf_p255_constants)
#endif
    ldp x19, x20, [x19]
    mov x15, xzr
    mov x16, xzr
    mov x17, xzr
    mul x1, x3, x7
    umulh x2, x3, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x8
    umulh x2, x3, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x7
    umulh x2, x4, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x9
    umulh x2, x3, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x8
    umulh x2, x4, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x7
    umulh x2, x5, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x19
    umulh x2, x11, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x10
    umulh x2, x3, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x9
    umulh x2, x4, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x8
    umulh x2, x5, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x7
    umulh x2, x6, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x19
    umulh x2, x12, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x20
    umulh x2, x11, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x14, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x4, x10
    umulh x2, x4, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x9
    umulh x2, x5, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x8
    umulh x2, x6, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x19
    umulh x2, x13, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x20
    umulh x2, x12, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x5, x10
    umulh x2, x5, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x9
    umulh x2, x6, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x19
    umulh x2, x14, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x20
    umulh x2, x13, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x6, x10
    umulh x2, x6, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x20
    umulh x2, x14, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mov x14, x15
    mov x7, #-1
    mov x8, #-1
    sub x9, x19, #1
    mov x10, x20
    subs x3, x11, x7
    sbcs x4, x12, x8
    sbcs x5, x13, x9
    sbcs x6, x14, x10
    sbcs xzr, x16, xzr
    csel x3, x11, x3, cc
    csel x4, x12, x4, cc
    csel x5, x13, x5, cc
    csel x6, x14, x6, cc
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    ldp x19, x20, [sp], #16
    ret
.p2align 4
.globl SYM(pqf_sqr_p255)
SYM(pqf_sqr_p255):
    stp x19, x20, [sp, #-16]!
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
#if defined(__APPLE__)
    adrp x19, SYM(pqf_p255_constants)@PAGE
    add x19, x19, SYM(pqf_p255_constants)@PAGEOFF
#else
    adrp x19, SYM(pqf_p255_constants)
    add x19, x19, :lo12:SYM(pqf_p255_constants)
#endif
    ldp x19, x20, [x19]
    mov x15, xzr
    mov x16, xzr
    mov x17, xzr
    mul x1, x3, x3
    umulh x2, x3, x3
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x4
    umulh x2, x3, x4
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x5
    umulh x2, x3, x5
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x4
    umulh x2, x4, x4
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x19
    umulh x2, x11, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x6
    umulh x2, x3, x6
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x5
    umulh x2, x4, x5
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x19
    umulh x2, x12, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x20
    umulh x2, x11, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x14, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x4, x6
    umulh x2, x4, x6
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x5
    umulh x2, x5, x5
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x19
    umulh x2, x13, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x20
    umulh x2, x12, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x5, x6
    umulh x2, x5, x6
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x19
    umulh x2, x14, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x20
    umulh x2, x13, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x6, x6
    umulh x2, x6, x6
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x20
    umulh x2, x14, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mov x14, x15
    mov x7, #-1
    mov x8, #-1
    sub x9, x19, #1
    mov x10, x20
    subs x3, x11, x7
    sbcs x4, x12, x8
    sbcs x5, x13, x9
    sbcs x6, x14, x10
    sbcs xzr, x16, xzr
    csel x3, x11, x3, cc
    csel x4, x12, x4, cc
    csel x5, x13, x5, cc
    csel x6, x14, x6, cc
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    ldp x19, x20, [sp], #16
    ret
.p2align 4
SYM(pqf_p255_constants):
    .quad 0xa7ecc14ec3fa83c8, 0x62d7f37f9815e5fc
.p2align 4
.globl SYM(pqf_fp2_sqr_p255)
SYM(pqf_fp2_sqr_p255):
    sub sp, sp, #96
    stp x19, x20, [sp, #80]
    stp x0, x30, [sp, #64]
    ldp x3, x4, [x1, #0]
    ldp x7, x8, [x1, #32]
    stp x3, x4, [sp, #0]
    stp x7, x8, [sp, #32]
    ldp x5, x6, [x1, #16]
    ldp x9, x10, [x1, #48]
    stp x5, x6, [sp, #16]
    stp x9, x10, [sp, #48]
#if defined(__APPLE__)
    adrp x19, SYM(pqf_p255_constants)@PAGE
    add x19, x19, SYM(pqf_p255_constants)@PAGEOFF
#else
    adrp x19, SYM(pqf_p255_constants)
    add x19, x19, :lo12:SYM(pqf_p255_constants)
#endif
    ldp x19, x20, [x19]
    adds x3, x3, x3
    adcs x4, x4, x4
    adcs x5, x5, x5
    adcs x6, x6, x6
    mov x15, xzr
    mov x16, xzr
    mov x17, xzr
    mul x1, x3, x7
    umulh x2, x3, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x8
    umulh x2, x3, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x7
    umulh x2, x4, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x9
    umulh x2, x3, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x8
    umulh x2, x4, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x7
    umulh x2, x5, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x19
    umulh x2, x11, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x10
    umulh x2, x3, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x9
    umulh x2, x4, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x8
    umulh x2, x5, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x7
    umulh x2, x6, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x19
    umulh x2, x12, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x20
    umulh x2, x11, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x14, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x4, x10
    umulh x2, x4, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x9
    umulh x2, x5, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x8
    umulh x2, x6, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x19
    umulh x2, x13, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x20
    umulh x2, x12, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x5, x10
    umulh x2, x5, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x9
    umulh x2, x6, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x19
    umulh x2, x14, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x20
    umulh x2, x13, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x6, x10
    umulh x2, x6, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x20
    umulh x2, x14, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mov x14, x15
    mov x7, #-1
    mov x8, #-1
    sub x9, x19, #1
    mov x10, x20
    subs x3, x11, x7
    sbcs x4, x12, x8
    sbcs x5, x13, x9
    sbcs x6, x14, x10
    sbcs x17, x16, xzr
    csel x11, x11, x3, cc
    csel x12, x12, x4, cc
    csel x13, x13, x5, cc
    csel x14, x14, x6, cc
    csel x16, x16, x17, cc
    stp x11, x12, [x0, #32]
    stp x13, x14, [x0, #48]
    ldp x3, x4, [sp, #0]
    ldp x7, x8, [sp, #32]
    ldp x5, x6, [sp, #16]
    ldp x9, x10, [sp, #48]
    adds x11, x3, x7
    adcs x12, x4, x8
    adcs x13, x5, x9
    adcs x14, x6, x10
    subs x3, x3, x7
    sbcs x4, x4, x8
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    mov x7, #-1
    mov x8, #-1
    sub x9, x19, #1
    mov x10, x20
    adds x7, x3, x7
    adcs x8, x4, x8
    adcs x9, x5, x9
    adcs x10, x6, x10
    mov x3, x11
    mov x4, x12
    mov x5, x13
    mov x6, x14
    mov x15, xzr
    mov x16, xzr
    mov x17, xzr
    mul x1, x3, x7
    umulh x2, x3, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x8
    umulh x2, x3, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x7
    umulh x2, x4, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x9
    umulh x2, x3, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x8
    umulh x2, x4, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x7
    umulh x2, x5, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x19
    umulh x2, x11, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x3, x10
    umulh x2, x3, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x4, x9
    umulh x2, x4, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x8
    umulh x2, x5, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x7
    umulh x2, x6, x7
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x19
    umulh x2, x12, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x11, x20
    umulh x2, x11, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x14, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x4, x10
    umulh x2, x4, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x5, x9
    umulh x2, x5, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x8
    umulh x2, x6, x8
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x19
    umulh x2, x13, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x12, x20
    umulh x2, x12, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x11, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x5, x10
    umulh x2, x5, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x6, x9
    umulh x2, x6, x9
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x19
    umulh x2, x14, x19
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x13, x20
    umulh x2, x13, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x12, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mul x1, x6, x10
    umulh x2, x6, x10
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mul x1, x14, x20
    umulh x2, x14, x20
    adds x15, x15, x1
    adcs x16, x16, x2
    adc x17, x17, xzr
    mov x13, x15
    mov x15, x16
    mov x16, x17
    mov x17, xzr
    mov x14, x15
    mov x7, #-1
    mov x8, #-1
    sub x9, x19, #1
    mov x10, x20
    subs x3, x11, x7
    sbcs x4, x12, x8
    sbcs x5, x13, x9
    sbcs x6, x14, x10
    sbcs x17, x16, xzr
    csel x11, x11, x3, cc
    csel x12, x12, x4, cc
    csel x13, x13, x5, cc
    csel x14, x14, x6, cc
    csel x16, x16, x17, cc
    subs x3, x11, x7
    sbcs x4, x12, x8
    sbcs x5, x13, x9
    sbcs x6, x14, x10
    sbcs x17, x16, xzr
    csel x11, x11, x3, cc
    csel x12, x12, x4, cc
    csel x13, x13, x5, cc
    csel x14, x14, x6, cc
    csel x16, x16, x17, cc
    stp x11, x12, [x0, #0]
    stp x13, x14, [x0, #16]
    ldp x0, x30, [sp, #64]
    ldp x19, x20, [sp, #80]
    add sp, sp, #96
    ret
