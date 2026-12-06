#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
.arch armv8-a+crypto
#endif
.text
.macro ROUND key
    aese v0.16b, \key
    aese v1.16b, \key
    aese v2.16b, \key
    aese v3.16b, \key
    aese v4.16b, \key
    aese v5.16b, \key
    aese v6.16b, \key
    aese v7.16b, \key
    aesmc v0.16b, v0.16b
    aesmc v1.16b, v1.16b
    aesmc v2.16b, v2.16b
    aesmc v3.16b, v3.16b
    aesmc v4.16b, v4.16b
    aesmc v5.16b, v5.16b
    aesmc v6.16b, v6.16b
    aesmc v7.16b, v7.16b
.endm
.macro COUNTER reg
    fmov d\reg, x4
    add w4, w4, #1
.endm
.p2align 4
.globl SYM(AES128_CTR_zero_sch)
/* The original stream is LE32(counter) || 12 zero bytes, NOT standard CTR.
 * Keep all eleven round keys resident and interleave eight independent blocks.
 */
SYM(AES128_CTR_zero_sch):
    cbz x1, 4f
    mov w4, w0
    ldp q16, q17, [x2]
    ldp q18, q19, [x2, #32]
    ldp q20, q21, [x2, #64]
    ldp q22, q23, [x2, #96]
    ldp q24, q25, [x2, #128]
    ldr q26, [x2, #160]
1:
    cmp x1, #8
    b.lo 3f
    COUNTER 0
    COUNTER 1
    COUNTER 2
    COUNTER 3
    COUNTER 4
    COUNTER 5
    COUNTER 6
    COUNTER 7
    ROUND v16.16b
    ROUND v17.16b
    ROUND v18.16b
    ROUND v19.16b
    ROUND v20.16b
    ROUND v21.16b
    ROUND v22.16b
    ROUND v23.16b
    ROUND v24.16b
    aese v0.16b, v25.16b
    aese v1.16b, v25.16b
    aese v2.16b, v25.16b
    aese v3.16b, v25.16b
    aese v4.16b, v25.16b
    aese v5.16b, v25.16b
    aese v6.16b, v25.16b
    aese v7.16b, v25.16b
    eor v0.16b, v0.16b, v26.16b
    eor v1.16b, v1.16b, v26.16b
    eor v2.16b, v2.16b, v26.16b
    eor v3.16b, v3.16b, v26.16b
    eor v4.16b, v4.16b, v26.16b
    eor v5.16b, v5.16b, v26.16b
    eor v6.16b, v6.16b, v26.16b
    eor v7.16b, v7.16b, v26.16b
    stp q0, q1, [x3], #32
    stp q2, q3, [x3], #32
    stp q4, q5, [x3], #32
    stp q6, q7, [x3], #32
    sub x1, x1, #8
    cbnz x1, 1b
    ret
3:
    COUNTER 0
    mov x5, x2
    mov w6, #9
2:
    ldr q27, [x5], #16
    aese v0.16b, v27.16b
    aesmc v0.16b, v0.16b
    subs w6, w6, #1
    b.ne 2b
    aese v0.16b, v25.16b
    eor v0.16b, v0.16b, v26.16b
    str q0, [x3], #16
    subs x1, x1, #1
    b.ne 3b
4:
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
