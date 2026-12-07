#ifdef __APPLE__
#define PQF_SYM(x) _##x
#else
#define PQF_SYM(x) x
#endif
.text
.globl PQF_SYM(fp_add)
.p2align 4
PQF_SYM(fp_add):
    ldp x3, x4, [x1]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x2]
    ldp x9, x10, [x2, #16]
    adds x3, x3, x7
    adcs x4, x4, x8
    adcs x5, x5, x9
    adcs x6, x6, x10
    movz x11, #65535
    movk x11, #65535, lsl #16
    movk x11, #65535, lsl #32
    movk x11, #65535, lsl #48
    movz x12, #65535
    movk x12, #65535, lsl #16
    movk x12, #65535, lsl #32
    movk x12, #65535, lsl #48
    movz x13, #33735
    movk x13, #50170, lsl #16
    movk x13, #49486, lsl #32
    movk x13, #42988, lsl #48
    movz x14, #58876
    movk x14, #38933, lsl #16
    movk x14, #62335, lsl #32
    movk x14, #25303, lsl #48
    subs x7, x3, x11
    sbcs x8, x4, x12
    sbcs x9, x5, x13
    sbcs x10, x6, x14
    csel x3, x3, x7, cc
    csel x4, x4, x8, cc
    csel x5, x5, x9, cc
    csel x6, x6, x10, cc
    stp x3, x4, [x0]
    stp x5, x6, [x0, #16]
    ret
.globl PQF_SYM(fp_sub)
.p2align 4
PQF_SYM(fp_sub):
    ldp x3, x4, [x1]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x2]
    ldp x9, x10, [x2, #16]
    subs x3, x3, x7
    sbcs x4, x4, x8
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    csetm x15, cc
    movz x11, #65535
    movk x11, #65535, lsl #16
    movk x11, #65535, lsl #32
    movk x11, #65535, lsl #48
    movz x12, #65535
    movk x12, #65535, lsl #16
    movk x12, #65535, lsl #32
    movk x12, #65535, lsl #48
    movz x13, #33735
    movk x13, #50170, lsl #16
    movk x13, #49486, lsl #32
    movk x13, #42988, lsl #48
    movz x14, #58876
    movk x14, #38933, lsl #16
    movk x14, #62335, lsl #32
    movk x14, #25303, lsl #48
    and x11, x11, x15
    and x12, x12, x15
    and x13, x13, x15
    and x14, x14, x15
    adds x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    stp x3, x4, [x0]
    stp x5, x6, [x0, #16]
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
