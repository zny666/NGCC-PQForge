#ifdef __APPLE__
#define FN _pqf_f1600
#define TESTFN _pqf_test_preserved
#else
#define FN pqf_f1600
#define TESTFN pqf_test_preserved
#endif
.text
.p2align 4
.globl TESTFN
TESTFN:
    sub sp, sp, #80
    stp d8, d9, [sp, #0]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    stp x29, x30, [sp, #64]
    mov x9, #0x5a58
    fmov d8, x9
    add x9, x9, #1
    fmov d9, x9
    add x9, x9, #1
    fmov d10, x9
    add x9, x9, #1
    fmov d11, x9
    add x9, x9, #1
    fmov d12, x9
    add x9, x9, #1
    fmov d13, x9
    add x9, x9, #1
    fmov d14, x9
    add x9, x9, #1
    fmov d15, x9
    bl FN
    mov x10, #0x5a58
    fmov x9, d8
    eor x0, x9, x10
    fmov x9, d9
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    fmov x9, d10
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    fmov x9, d11
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    fmov x9, d12
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    fmov x9, d13
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    fmov x9, d14
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    fmov x9, d15
    add x10, x10, #1
    eor x9, x9, x10
    orr x0, x0, x9
    ldp d8, d9, [sp, #0]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp x29, x30, [sp, #64]
    add sp, sp, #80
    ret
