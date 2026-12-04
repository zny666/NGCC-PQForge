#ifdef __APPLE__
#define PROBE _iphe_abi_probe
#else
#define PROBE iphe_abi_probe
#endif

.macro check_gpr reg, value, bit
    cmp x\reg, #\value
    cset w4, ne
    orr w0, w0, w4, lsl #\bit
.endm
.macro check_simd reg, value, bit
    fmov x4, d\reg
    cmp x4, #\value
    cset w4, ne
    orr w0, w0, w4, lsl #\bit
.endm
.macro seed_simd reg, value
    mov x4, #\value
    fmov d\reg, x4
.endm

.text
.p2align 4
.globl PROBE
/* x0=three-argument leaf function, x1=state, x2=input, w3=count. */
PROBE:
    sub sp, sp, #176
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    stp d8, d9, [sp, #96]
    stp d10, d11, [sp, #112]
    stp d12, d13, [sp, #128]
    stp d14, d15, [sp, #144]
    mov x4, sp
    str x4, [sp, #160]
    mov x16, x0
    mov x0, x1
    mov x1, x2
    mov w2, w3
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
    seed_simd 8, 108
    seed_simd 9, 109
    seed_simd 10, 110
    seed_simd 11, 111
    seed_simd 12, 112
    seed_simd 13, 113
    seed_simd 14, 114
    seed_simd 15, 115
    blr x16
    mov w0, #0
    check_gpr 19, 19, 0
    check_gpr 20, 20, 1
    check_gpr 21, 21, 2
    check_gpr 22, 22, 3
    check_gpr 23, 23, 4
    check_gpr 24, 24, 5
    check_gpr 25, 25, 6
    check_gpr 26, 26, 7
    check_gpr 27, 27, 8
    check_gpr 28, 28, 9
    check_gpr 29, 29, 10
    check_simd 8, 108, 11
    check_simd 9, 109, 12
    check_simd 10, 110, 13
    check_simd 11, 111, 14
    check_simd 12, 112, 15
    check_simd 13, 113, 16
    check_simd 14, 114, 17
    check_simd 15, 115, 18
    mov x4, sp
    ldr x5, [sp, #160]
    cmp x4, x5
    cset w4, ne
    orr w0, w0, w4, lsl #19
    ldp x19, x20, [sp, #0]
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
