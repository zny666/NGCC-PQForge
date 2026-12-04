#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* Test-only: (function, arg0..arg5). Return a nonzero ABI violation mask.
 * Not included in production implementation.json. */
.globl SYM(pqf_vdoo_test_abi)
SYM(pqf_vdoo_test_abi):
    sub sp, sp, #224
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
    mov x29, sp
    mov x16, x0
    mov x0, x1
    mov x1, x2
    mov x2, x3
    mov x3, x4
    mov x4, x5
    mov x5, x6
    mov x19, #19
    mov x20, #20
    mov x21, #21
    mov x22, #22
    mov x23, #23
    mov x24, #24
    mov x25, #25
    mov x26, #26
    mov x27, #27
    mov x28, #28
    mov x9, #0x1234
    fmov d8, x9
    fmov d9, x9
    fmov d10, x9
    fmov d11, x9
    fmov d12, x9
    fmov d13, x9
    fmov d14, x9
    fmov d15, x9
    blr x16
    mov x0, #0
.macro check reg, value
    cmp \reg, #\value
    cset x10, ne
    orr x0, x0, x10
.endm
    check x19, 19
    check x20, 20
    check x21, 21
    check x22, 22
    check x23, 23
    check x24, 24
    check x25, 25
    check x26, 26
    check x27, 27
    check x28, 28
    mov x9, sp
    cmp x29, x9
    cset x10, ne
    orr x0, x0, x10
.macro check_d reg
    fmov x9, \reg
    mov x11, #0x1234
    cmp x9, x11
    cset x10, ne
    orr x0, x0, x10
.endm
    check_d d8
    check_d d9
    check_d d10
    check_d d11
    check_d d12
    check_d d13
    check_d d14
    check_d d15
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
    add sp, sp, #224
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
