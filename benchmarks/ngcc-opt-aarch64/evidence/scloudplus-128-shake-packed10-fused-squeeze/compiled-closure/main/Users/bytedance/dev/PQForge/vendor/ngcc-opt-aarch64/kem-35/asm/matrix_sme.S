/* Signed 16-bit inputs, modulo-2^16 output after narrowing in the C glue.
 * Pair-major A[K/2][16][2] and B[K/2][16][2] feed SME outer products. */
.arch armv9.2-a+sme2
#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_scloud_gemm16x16)
/* x0: int32_t output[16][16]; x1/x2 packed A/B; x3: positive even K.
 * Private ZA, entered and left in non-streaming mode with ZA disabled. */
SYM(pqf_scloud_gemm16x16):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    smstart
    cntw x4
    cmp x4, #16
    b.ne Lbad
    ptrue p0.h
    ptrue p1.s
    zero {za}
Lpair:
    ldr z0, [x1]
    ldr z1, [x2]
    add x1, x1, #64
    add x2, x2, #64
    smopa za0.s, p0/m, p0/m, z0.h, z1.h
    subs x3, x3, #2
    b.ne Lpair
    mov w12, #0
Lrow:
    mova z0.s, p1/m, za0h.s[w12, 0]
    str z0, [x0]
    add x0, x0, #64
    add w12, w12, #1
    cmp w12, #16
    b.ne Lrow
    mov w0, #0
    b Ldone
Lbad:
    mov w0, #1
Ldone:
    smstop
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
