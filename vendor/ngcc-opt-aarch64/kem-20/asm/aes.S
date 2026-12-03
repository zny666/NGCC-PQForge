#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro ROUND
    aese v0.16b, v16.16b
    aese v1.16b, v16.16b
    aese v2.16b, v16.16b
    aese v3.16b, v16.16b
    aese v4.16b, v16.16b
    aese v5.16b, v16.16b
    aese v6.16b, v16.16b
    aese v7.16b, v16.16b
    aesmc v0.16b, v0.16b
    aesmc v1.16b, v1.16b
    aesmc v2.16b, v2.16b
    aesmc v3.16b, v3.16b
    aesmc v4.16b, v4.16b
    aesmc v5.16b, v5.16b
    aesmc v6.16b, v6.16b
    aesmc v7.16b, v7.16b
.endm
.macro LAST reg
    aese v\reg\().16b, v16.16b
    eor v\reg\().16b, v\reg\().16b, v17.16b
.endm
.p2align 4
.globl SYM(AES128_ECB_enc_sch)
SYM(AES128_ECB_enc_sch):
    mov w4, #10
    b Lentry
.p2align 4
.globl SYM(AES256_ECB_enc_sch)
SYM(AES256_ECB_enc_sch):
    mov w4, #14
Lentry:
    cbz x1, Ldone
    cmp x1, #128
    b.lo Lsingle
    ldp q0, q1, [x0], #32
    ldp q2, q3, [x0], #32
    ldp q4, q5, [x0], #32
    ldp q6, q7, [x0], #32
    mov x5, x2
    sub w6, w4, #1
Lround:
    ldr q16, [x5], #16
    ROUND
    subs w6, w6, #1
    b.ne Lround
    ldp q16, q17, [x5]
    LAST 0
    LAST 1
    LAST 2
    LAST 3
    LAST 4
    LAST 5
    LAST 6
    LAST 7
    stp q0, q1, [x3], #32
    stp q2, q3, [x3], #32
    stp q4, q5, [x3], #32
    stp q6, q7, [x3], #32
    sub x1, x1, #128
    b Lentry
Lsingle:
    ldr q0, [x0], #16
    mov x5, x2
    sub w6, w4, #1
Lsingle_round:
    ldr q16, [x5], #16
    aese v0.16b, v16.16b
    aesmc v0.16b, v0.16b
    subs w6, w6, #1
    b.ne Lsingle_round
    ldp q16, q17, [x5]
    LAST 0
    str q0, [x3], #16
    subs x1, x1, #16
    b.ne Lsingle
Ldone:
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
