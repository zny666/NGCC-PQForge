#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* (function, six uint64 arguments); return nonzero on ABI corruption.
 * AAPCS64 preserves only the low 64 bits of v8-v15. x18 is untouched. */
.p2align 4
.globl SYM(pqf_vdoo_check_abi)
SYM(pqf_vdoo_check_abi):
    stp x19, x20, [sp, #-160]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    stp d8, d9, [sp, #96]
    stp d10, d11, [sp, #112]
    stp d12, d13, [sp, #128]
    stp d14, d15, [sp, #144]
    mov x19, #0x5a
    mov x20, #0x5a
    mov x21, #0x5a
    mov x22, #0x5a
    mov x23, #0x5a
    mov x24, #0x5a
    mov x25, #0x5a
    mov x26, #0x5a
    mov x27, #0x5a
    mov x28, #0x5a
    mov x29, #0x5a
    fmov d8, x19
    fmov d9, x19
    fmov d10, x19
    fmov d11, x19
    fmov d12, x19
    fmov d13, x19
    fmov d14, x19
    fmov d15, x19
    mov x16, x0
    mov x9, x1
    ldp x0, x1, [x9]
    ldp x2, x3, [x9, #16]
    ldp x4, x5, [x9, #32]
    blr x16
    mov x0, #0
    mov x10, #0x5a
.macro check_gpr reg
    eor x9, \reg, x10
    orr x0, x0, x9
.endm
    check_gpr x19
    check_gpr x20
    check_gpr x21
    check_gpr x22
    check_gpr x23
    check_gpr x24
    check_gpr x25
    check_gpr x26
    check_gpr x27
    check_gpr x28
    check_gpr x29
.macro check_simd reg
    fmov x9, \reg
    mov x10, #0x5a
    eor x9, x9, x10
    orr x0, x0, x9
.endm
    check_simd d8
    check_simd d9
    check_simd d10
    check_simd d11
    check_simd d12
    check_simd d13
    check_simd d14
    check_simd d15
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    ldp d8, d9, [sp, #96]
    ldp d10, d11, [sp, #112]
    ldp d12, d13, [sp, #128]
    ldp d14, d15, [sp, #144]
    ldp x19, x20, [sp], #160
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
