#ifdef __APPLE__
#define CNAME(x) _##x
#else
#define CNAME(x) x
#endif
.text
.p2align 2
.macro CHECK_GPR reg,value
    cmp \reg, #\value
    b.ne 2f
.endm
.macro CHECK_SIMD reg,value
    fmov x9, \reg
    cmp x9, #\value
    b.ne 2f
.endm
/* int check_abi(void *fn, uint64_t args[8]); x18 is never touched. */
.globl CNAME(pqf_aigis_check_abi)
CNAME(pqf_aigis_check_abi):
    sub sp, sp, #176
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
    mov x9, sp
    str x9, [sp, #160]
    mov x16, x0
    mov x17, x1
    ldp x0, x1, [x17]
    ldp x2, x3, [x17, #16]
    ldp x4, x5, [x17, #32]
    ldp x6, x7, [x17, #48]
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
    mov x29, #29
    mov x9, #8
    fmov d8, x9
    mov x9, #9
    fmov d9, x9
    mov x9, #10
    fmov d10, x9
    mov x9, #11
    fmov d11, x9
    mov x9, #12
    fmov d12, x9
    mov x9, #13
    fmov d13, x9
    mov x9, #14
    fmov d14, x9
    mov x9, #15
    fmov d15, x9
    blr x16
    mov x9, sp
    ldr x10, [sp, #160]
    cmp x9, x10
    b.ne 2f
    tst x9, #15
    b.ne 2f
    CHECK_GPR x19,19
    CHECK_GPR x20,20
    CHECK_GPR x21,21
    CHECK_GPR x22,22
    CHECK_GPR x23,23
    CHECK_GPR x24,24
    CHECK_GPR x25,25
    CHECK_GPR x26,26
    CHECK_GPR x27,27
    CHECK_GPR x28,28
    CHECK_GPR x29,29
    CHECK_SIMD d8,8
    CHECK_SIMD d9,9
    CHECK_SIMD d10,10
    CHECK_SIMD d11,11
    CHECK_SIMD d12,12
    CHECK_SIMD d13,13
    CHECK_SIMD d14,14
    CHECK_SIMD d15,15
    mov w0, #0
    b 3f
2:
    mov w0, #1
3:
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
    add sp, sp, #176
    ret
