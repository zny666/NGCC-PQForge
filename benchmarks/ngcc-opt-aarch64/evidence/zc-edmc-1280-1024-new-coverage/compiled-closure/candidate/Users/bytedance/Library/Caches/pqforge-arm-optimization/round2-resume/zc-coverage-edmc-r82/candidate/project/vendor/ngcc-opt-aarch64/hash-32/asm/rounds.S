/* ZuD1280 arithmetic leaf: x0 state, x1 ordered constants, w2 count.
 * No calls. All twenty lanes remain in registers across rounds.
 */
#ifdef __APPLE__
#define LEAF _pqf_zcedmc1280_rounds
#else
#define LEAF pqf_zcedmc1280_rounds
#endif
.text
.p2align 4
.globl LEAF

.macro CHI a, b, c, d, e
    bic x24, \c, \b
    bic x25, \d, \c
    bic x26, \e, \d
    bic x27, \a, \e
    bic x28, \b, \a
    eor \a, \a, x24
    eor \b, \b, x25
    eor \c, \c, x26
    eor \d, \d, x27
    eor \e, \e, x28
.endm

.macro RHO
    ror x24, x10, #59
    ror x10, x9, #59
    ror x9, x8, #59
    ror x8, x7, #59
    mov x7, x24
    ror x24, x11, #40
    ror x11, x12, #40
    ror x12, x13, #40
    ror x13, x14, #40
    mov x14, x24
    ror x15, x15, #63
    ror x16, x16, #63
    ror x17, x17, #63
    ror x19, x19, #63
    ror x24, x20, #61
    ror x25, x21, #61
    ror x20, x22, #61
    ror x21, x23, #61
    mov x22, x24
    mov x23, x25
.endm

LEAF:
    cbz w2, 2f
    stp x19, x20, [sp, #-80]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    ldp x3, x4, [x0]
    ldp x5, x6, [x0, #16]
    ldp x7, x8, [x0, #32]
    ldp x9, x10, [x0, #48]
    ldp x11, x12, [x0, #64]
    ldp x13, x14, [x0, #80]
    ldp x15, x16, [x0, #96]
    ldp x17, x19, [x0, #112]
    ldp x20, x21, [x0, #128]
    ldp x22, x23, [x0, #144]
1:
    ldr x24, [x1], #8
    eor x3, x3, x24
    CHI x3, x7, x11, x15, x20
    CHI x4, x8, x12, x16, x21
    CHI x5, x9, x13, x17, x22
    CHI x6, x10, x14, x19, x23
    RHO
    eor x24, x3, x7
    eor x24, x24, x11
    eor x24, x24, x15
    eor x24, x24, x20
    eor x25, x4, x8
    eor x25, x25, x12
    eor x25, x25, x16
    eor x25, x25, x21
    eor x26, x5, x9
    eor x26, x26, x13
    eor x26, x26, x17
    eor x26, x26, x22
    eor x27, x6, x10
    eor x27, x27, x14
    eor x27, x27, x19
    eor x27, x27, x23
    ror x28, x24, #59
    eor x24, x28, x24, ror #50
    ror x28, x25, #59
    eor x25, x28, x25, ror #50
    ror x28, x26, #59
    eor x26, x28, x26, ror #50
    ror x28, x27, #59
    eor x27, x28, x27, ror #50
    eor x3, x3, x27
    eor x7, x7, x27
    eor x11, x11, x27
    eor x15, x15, x27
    eor x20, x20, x27
    eor x4, x4, x24
    eor x8, x8, x24
    eor x12, x12, x24
    eor x16, x16, x24
    eor x21, x21, x24
    eor x5, x5, x25
    eor x9, x9, x25
    eor x13, x13, x25
    eor x17, x17, x25
    eor x22, x22, x25
    eor x6, x6, x26
    eor x10, x10, x26
    eor x14, x14, x26
    eor x19, x19, x26
    eor x23, x23, x26
    RHO
    subs w2, w2, #1
    b.ne 1b
    stp x3, x4, [x0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    stp x9, x10, [x0, #48]
    stp x11, x12, [x0, #64]
    stp x13, x14, [x0, #80]
    stp x15, x16, [x0, #96]
    stp x17, x19, [x0, #112]
    stp x20, x21, [x0, #128]
    stp x22, x23, [x0, #144]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x19, x20, [sp], #80
2:
    ret
