/* Byte-field dot products, at most 512 columns. No secret-dependent branches. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_qing_dot)
/* uint32_t dot(const uint8_t *a, const uint8_t *b, size_t cols) */
SYM(pqf_qing_dot):
    movi v0.4s, #0
    mov x3, #0
    cmp x2, #16
    b.lo 2f
1:
    ldr q16, [x0], #16
    ldr q17, [x1], #16
    umull v18.8h, v16.8b, v17.8b
    umull2 v19.8h, v16.16b, v17.16b
    uadalp v0.4s, v18.8h
    uadalp v0.4s, v19.8h
    sub x2, x2, #16
    cmp x2, #16
    b.hs 1b
2:
    addv s0, v0.4s
    fmov w3, s0
    cbz x2, 4f
3:
    ldrb w4, [x0], #1
    ldrb w5, [x1], #1
    madd w3, w4, w5, w3
    subs x2, x2, #1
    b.ne 3b
4:
    mov w0, w3
    ret

.p2align 4
.globl SYM(pqf_qing_dot4)
/* void dot4(uint32_t sums[4], const uint8_t *M, const uint8_t *v, size_t cols) */
SYM(pqf_qing_dot4):
    add x4, x1, x3
    add x5, x4, x3
    add x6, x5, x3
    movi v0.4s, #0
    movi v1.4s, #0
    movi v2.4s, #0
    movi v3.4s, #0
    cmp x3, #16
    b.lo 6f
5:
    ldr q16, [x2], #16
    ldr q17, [x1], #16
    ldr q18, [x4], #16
    ldr q19, [x5], #16
    ldr q20, [x6], #16
    umull v21.8h, v17.8b, v16.8b
    umull2 v22.8h, v17.16b, v16.16b
    uadalp v0.4s, v21.8h
    uadalp v0.4s, v22.8h
    umull v21.8h, v18.8b, v16.8b
    umull2 v22.8h, v18.16b, v16.16b
    uadalp v1.4s, v21.8h
    uadalp v1.4s, v22.8h
    umull v21.8h, v19.8b, v16.8b
    umull2 v22.8h, v19.16b, v16.16b
    uadalp v2.4s, v21.8h
    uadalp v2.4s, v22.8h
    umull v21.8h, v20.8b, v16.8b
    umull2 v22.8h, v20.16b, v16.16b
    uadalp v3.4s, v21.8h
    uadalp v3.4s, v22.8h
    sub x3, x3, #16
    cmp x3, #16
    b.hs 5b
6:
    addv s0, v0.4s
    addv s1, v1.4s
    addv s2, v2.4s
    addv s3, v3.4s
    fmov w9, s0
    fmov w10, s1
    fmov w11, s2
    fmov w12, s3
    cbz x3, 8f
7:
    ldrb w13, [x2], #1
    ldrb w14, [x1], #1
    ldrb w15, [x4], #1
    ldrb w16, [x5], #1
    ldrb w17, [x6], #1
    madd w9, w14, w13, w9
    madd w10, w15, w13, w10
    madd w11, w16, w13, w11
    madd w12, w17, w13, w12
    subs x3, x3, #1
    b.ne 7b
8:
    stp w9, w10, [x0]
    stp w11, w12, [x0, #8]
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
