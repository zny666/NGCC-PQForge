#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro SETX reg
    mov \reg, #0x3535
.endm
.macro CHECKX reg
    cmp \reg, x10
    b.ne 1f
.endm
.macro CHECKD reg
    fmov x9, \reg
    cmp x9, x10
    b.ne 1f
.endm
.p2align 4
.globl SYM(pqf_scloud_check_abi)
/* Test-only function pointer call with seven integer/pointer arguments.
 * Verify x19-x29 and the ABI-preserved low halves of v8-v15.
 */
SYM(pqf_scloud_check_abi):
    sub sp, sp, #160
    stp x19, x20, [sp]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp d8, d9, [sp, #80]
    stp d10, d11, [sp, #96]
    stp d12, d13, [sp, #112]
    stp d14, d15, [sp, #128]
    stp x29, x30, [sp, #144]
    mov x16, x0
    mov x17, x1
    SETX x19
    SETX x20
    SETX x21
    SETX x22
    SETX x23
    SETX x24
    SETX x25
    SETX x26
    SETX x27
    SETX x28
    SETX x29
    fmov d8, x19
    fmov d9, x19
    fmov d10, x19
    fmov d11, x19
    fmov d12, x19
    fmov d13, x19
    fmov d14, x19
    fmov d15, x19
    ldp x0, x1, [x17]
    ldp x2, x3, [x17, #16]
    ldp x4, x5, [x17, #32]
    ldr x6, [x17, #48]
    blr x16
    mov x10, #0x3535
    CHECKX x19
    CHECKX x20
    CHECKX x21
    CHECKX x22
    CHECKX x23
    CHECKX x24
    CHECKX x25
    CHECKX x26
    CHECKX x27
    CHECKX x28
    CHECKX x29
    CHECKD d8
    CHECKD d9
    CHECKD d10
    CHECKD d11
    CHECKD d12
    CHECKD d13
    CHECKD d14
    CHECKD d15
    mov w0, #0
    b 2f
1:
    mov w0, #1
2:
    ldp x19, x20, [sp]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp d8, d9, [sp, #80]
    ldp d10, d11, [sp, #96]
    ldp d12, d13, [sp, #112]
    ldp d14, d15, [sp, #128]
    ldp x29, x30, [sp, #144]
    add sp, sp, #160
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
