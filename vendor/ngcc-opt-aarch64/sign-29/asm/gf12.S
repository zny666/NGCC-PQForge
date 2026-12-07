/* GF(2^12), x^12+x^3+1. Valid inputs 0..4095.
 * Scalar x0=a, x1=b, return w0. Vector x0=out,x1=in,w2=b,x3=count.
 * Exact in-place vector output is permitted. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_tins_mul12)
SYM(pqf_tins_mul12):
    uxth w0, w0
    uxth w1, w1
    fmov d0, x0
    fmov d1, x1
    pmull v2.1q, v0.1d, v1.1d
    fmov x4, d2
    lsr w5, w4, #12
    and w4, w4, #0xfff
    eor w4, w4, w5
    eor w4, w4, w5, lsl #3
    lsr w5, w4, #12
    and w4, w4, #0xfff
    eor w4, w4, w5
    eor w0, w4, w5, lsl #3
    ret
.p2align 4
.globl SYM(pqf_tins_scale12)
SYM(pqf_tins_scale12):
    uxth w2, w2
    dup v1.2d, x2
    mov w4, #0xfff
    dup v16.4s, w4
1:
    cmp x3, #8
    b.lo 3f
    ldr q0, [x1], #16
    /* Two 12-bit coefficients in each 64-bit operand, spaced by 32 bits:
     * their 23-bit products never overlap. */
    ushll v4.4s, v0.4h, #0
    ushll2 v5.4s, v0.8h, #0
    pmull v2.1q, v4.1d, v1.1d
    pmull2 v3.1q, v4.2d, v1.2d
    pmull v6.1q, v5.1d, v1.1d
    pmull2 v7.1q, v5.2d, v1.2d
    ins v2.d[1], v3.d[0]
    ins v6.d[1], v7.d[0]
    .rept 2
        ushr v4.4s, v2.4s, #12
        ushr v5.4s, v6.4s, #12
        and v2.16b, v2.16b, v16.16b
        and v6.16b, v6.16b, v16.16b
        eor v2.16b, v2.16b, v4.16b
        eor v6.16b, v6.16b, v5.16b
        shl v4.4s, v4.4s, #3
        shl v5.4s, v5.4s, #3
        eor v2.16b, v2.16b, v4.16b
        eor v6.16b, v6.16b, v5.16b
    .endr
    xtn v3.4h, v2.4s
    xtn2 v3.8h, v6.4s
    str q3, [x0], #16
    sub x3, x3, #8
    b 1b
3:
    cbz x3, 5f
    ldrh w4, [x1], #2
    fmov d0, x4
    fmov d1, x2
    pmull v2.1q, v0.1d, v1.1d
    fmov x4, d2
    lsr w5, w4, #12
    and w4, w4, #0xfff
    eor w4, w4, w5
    eor w4, w4, w5, lsl #3
    lsr w5, w4, #12
    and w4, w4, #0xfff
    eor w4, w4, w5
    eor w4, w4, w5, lsl #3
    strh w4, [x0], #2
    subs x3, x3, #1
    b.ne 3b
5:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
