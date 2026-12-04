#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_uvw_test_abi)
SYM(pqf_uvw_test_abi):
    sub sp, sp, #160
    stp x19, x20, [sp]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    stp d8, d9, [sp, #96]
    stp d10, d11, [sp, #112]
    stp d12, d13, [sp, #128]
    stp d14, d15, [sp, #144]
    mov x16, x0
.macro set_gpr n
    mov x\n, #\n
.endm
.irp n,19,20,21,22,23,24,25,26,27,28,29
    set_gpr \n
.endr
.macro set_vec n
    movi v\n\().8b, #\n
.endm
.irp n,8,9,10,11,12,13,14,15
    set_vec \n
.endr
    blr x16
    mov w0, #0
.macro check_gpr n
    cmp x\n, #\n
    cset w9, ne
    orr w0, w0, w9
.endm
.irp n,19,20,21,22,23,24,25,26,27,28,29
    check_gpr \n
.endr
.macro check_vec n
    movi v0.8b, #\n
    mov x9, v0.d[0]
    mov x10, v\n\().d[0]
    cmp x9, x10
    cset w9, ne
    orr w0, w0, w9
.endm
.irp n,8,9,10,11,12,13,14,15
    check_vec \n
.endr
    ldp x19, x20, [sp]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    ldp d8, d9, [sp, #96]
    ldp d10, d11, [sp, #112]
    ldp d12, d13, [sp, #128]
    ldp d14, d15, [sp, #144]
    add sp, sp, #160
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
