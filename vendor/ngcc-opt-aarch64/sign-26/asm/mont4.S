#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.global SYM(pqf_mont_mul)
SYM(pqf_mont_mul):
    stp x19, x20, [sp, #-16]!
    stp x21, x22, [sp, #-16]!
    stp x23, x24, [sp, #-16]!
    stp x25, x26, [sp, #-16]!
    ldp x3, x4, [x1]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x2]
    ldp x9, x10, [x2, #16]
    mov x13, #0
    mov x14, #0
    mov x15, #0
    mul x11, x3, x7
    umulh x12, x3, x7
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x16, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mul x11, x3, x8
    umulh x12, x3, x8
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x4, x7
    umulh x12, x4, x7
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x17, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mul x11, x3, x9
    umulh x12, x3, x9
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x4, x8
    umulh x12, x4, x8
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x5, x7
    umulh x12, x5, x7
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x19, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mul x11, x3, x10
    umulh x12, x3, x10
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x4, x9
    umulh x12, x4, x9
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x5, x8
    umulh x12, x5, x8
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x6, x7
    umulh x12, x6, x7
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x20, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mul x11, x4, x10
    umulh x12, x4, x10
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x5, x9
    umulh x12, x5, x9
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x6, x8
    umulh x12, x6, x8
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x21, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mul x11, x5, x10
    umulh x12, x5, x10
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mul x11, x6, x9
    umulh x12, x6, x9
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x22, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mul x11, x6, x10
    umulh x12, x6, x10
    adds x13, x13, x11
    adcs x14, x14, x12
    adc x15, x15, xzr
    mov x23, x13
    mov x13, x14
    mov x14, x15
    mov x15, #0
    mov x24, x13
    mov x1, #0
    movz x25, #33736
    movk x25, #50170, lsl #16
    movk x25, #49486, lsl #32
    movk x25, #42988, lsl #48
    movz x26, #58876
    movk x26, #38933, lsl #16
    movk x26, #62335, lsl #32
    movk x26, #25303, lsl #48
    // p+1 has two zero low limbs; each low word cancels exactly.
    mul x11, x16, x25
    umulh x12, x16, x25
    mul x13, x16, x26
    umulh x14, x16, x26
    adds x12, x12, x13
    adc x14, x14, xzr
    adds x19, x19, x11
    adcs x20, x20, x12
    adcs x21, x21, x14
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x1, x1, xzr
    mul x11, x17, x25
    umulh x12, x17, x25
    mul x13, x17, x26
    umulh x14, x17, x26
    adds x12, x12, x13
    adc x14, x14, xzr
    adds x20, x20, x11
    adcs x21, x21, x12
    adcs x22, x22, x14
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x1, x1, xzr
    mul x11, x19, x25
    umulh x12, x19, x25
    mul x13, x19, x26
    umulh x14, x19, x26
    adds x12, x12, x13
    adc x14, x14, xzr
    adds x21, x21, x11
    adcs x22, x22, x12
    adcs x23, x23, x14
    adcs x24, x24, xzr
    adcs x1, x1, xzr
    mul x11, x20, x25
    umulh x12, x20, x25
    mul x13, x20, x26
    umulh x14, x20, x26
    adds x12, x12, x13
    adc x14, x14, xzr
    adds x22, x22, x11
    adcs x23, x23, x12
    adcs x24, x24, x14
    adcs x1, x1, xzr
    mov x3, #-1
    sub x25, x25, #1
    subs x7, x21, x3
    sbcs x8, x22, x3
    sbcs x9, x23, x25
    sbcs x10, x24, x26
    csel x7, x21, x7, cc
    csel x8, x22, x8, cc
    csel x9, x23, x9, cc
    csel x10, x24, x10, cc
    stp x7, x8, [x0]
    stp x9, x10, [x0, #16]
    ldp x25, x26, [sp], #16
    ldp x23, x24, [sp], #16
    ldp x21, x22, [sp], #16
    ldp x19, x20, [sp], #16
    ret
.p2align 4
.global SYM(pqf_mont_sqr)
SYM(pqf_mont_sqr):
    mov x2, x1
    b SYM(pqf_mont_mul)
