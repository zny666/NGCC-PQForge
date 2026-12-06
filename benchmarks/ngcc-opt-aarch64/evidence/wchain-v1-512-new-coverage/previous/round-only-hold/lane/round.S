#if defined(__APPLE__)
#define FN _wchain_v1_round_aarch64
#else
#define FN wchain_v1_round_aarch64
#endif
.text
.p2align 2
.globl FN
FN:
    stp x19, x20, [sp, #-32]!
    str x21, [sp, #16]
    ldr x3, [x0, #0]
    ldr x12, [x1, #0]
    ldr x13, [x2, #0]
    eor x3, x3, x12
    eor x3, x3, x13
    ldr x4, [x0, #8]
    ldr x12, [x1, #8]
    ldr x13, [x2, #8]
    eor x4, x4, x12
    eor x4, x4, x13
    ldr x5, [x0, #16]
    ldr x12, [x1, #16]
    ldr x13, [x2, #16]
    eor x5, x5, x12
    eor x5, x5, x13
    ldr x6, [x0, #24]
    ldr x12, [x1, #24]
    ldr x13, [x2, #24]
    eor x6, x6, x12
    eor x6, x6, x13
    ldr x7, [x0, #32]
    ldr x12, [x1, #32]
    ldr x13, [x2, #32]
    eor x7, x7, x12
    eor x7, x7, x13
    ldr x8, [x0, #40]
    ldr x12, [x1, #40]
    ldr x13, [x2, #40]
    eor x8, x8, x12
    eor x8, x8, x13
    ldr x9, [x0, #48]
    ldr x12, [x1, #48]
    ldr x13, [x2, #48]
    eor x9, x9, x12
    eor x9, x9, x13
    ldr x10, [x0, #56]
    ldr x12, [x1, #56]
    ldr x13, [x2, #56]
    eor x10, x10, x12
    eor x10, x10, x13
    ldr x11, [x0, #64]
    ldr x12, [x1, #64]
    ldr x13, [x2, #64]
    eor x11, x11, x12
    eor x11, x11, x13
    orn x12, x4, x5
    eor x12, x12, x3
    orn x13, x5, x6
    eor x13, x13, x4
    orn x14, x6, x7
    eor x14, x14, x5
    orn x15, x7, x8
    eor x15, x15, x6
    orn x16, x8, x9
    eor x16, x16, x7
    orn x17, x9, x10
    eor x17, x17, x8
    orn x19, x10, x11
    eor x19, x19, x9
    orn x20, x11, x3
    eor x20, x20, x10
    orn x21, x3, x4
    eor x21, x21, x11
    ror x3, x12, #59
    eor x3, x3, x16, ror #42
    eor x3, x3, x21, ror #61
    eor x3, x3, x15, ror #36
    eor x3, x3, x13, ror #37
    str x3, [x0, #0]
    ror x3, x16, #25
    eor x3, x3, x21, ror #5
    eor x3, x3, x15, ror #19
    eor x3, x3, x20, ror #61
    eor x3, x3, x17, ror #55
    str x3, [x0, #8]
    ror x3, x21, #10
    eor x3, x3, x15, ror #58
    eor x3, x3, x20, ror #44
    eor x3, x3, x14, ror #56
    eor x3, x3, x12, ror #16
    str x3, [x0, #16]
    ror x3, x15, #0
    eor x3, x3, x20, ror #7
    eor x3, x3, x14, ror #9
    eor x3, x3, x19, ror #18
    eor x3, x3, x16, ror #36
    str x3, [x0, #24]
    ror x3, x20, #3
    eor x3, x3, x14, ror #26
    eor x3, x3, x19, ror #0
    eor x3, x3, x13, ror #20
    eor x3, x3, x21, ror #12
    str x3, [x0, #32]
    ror x3, x14, #35
    eor x3, x3, x19, ror #54
    eor x3, x3, x13, ror #27
    eor x3, x3, x17, ror #45
    eor x3, x3, x15, ror #57
    str x3, [x0, #40]
    ror x3, x19, #8
    eor x3, x3, x13, ror #59
    eor x3, x3, x17, ror #14
    eor x3, x3, x12, ror #37
    eor x3, x3, x20, ror #51
    str x3, [x0, #48]
    ror x3, x13, #24
    eor x3, x3, x17, ror #54
    eor x3, x3, x12, ror #53
    eor x3, x3, x16, ror #10
    eor x3, x3, x14, ror #50
    str x3, [x0, #56]
    ror x3, x17, #61
    eor x3, x3, x12, ror #26
    eor x3, x3, x16, ror #28
    eor x3, x3, x21, ror #47
    eor x3, x3, x19, ror #51
    str x3, [x0, #64]
    ldr x21, [sp, #16]
    ldp x19, x20, [sp], #32
    ret
