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
    dup v1.8h, w2
    movi v6.8h, #1
    movi v7.8h, #9
    mov w4, #0xfff
    dup v16.8h, w4
1:
    cmp x3, #8
    b.lo 3f
    ldr q0, [x1], #16
    mov v2.16b, v1.16b
    movi v3.16b, #0
    .rept 12
        and v4.16b, v2.16b, v6.16b
        neg v4.8h, v4.8h
        and v4.16b, v4.16b, v0.16b
        eor v3.16b, v3.16b, v4.16b
        ushr v2.8h, v2.8h, #1
        ushr v5.8h, v0.8h, #11
        neg v5.8h, v5.8h
        and v5.16b, v5.16b, v7.16b
        shl v0.8h, v0.8h, #1
        and v0.16b, v0.16b, v16.16b
        eor v0.16b, v0.16b, v5.16b
    .endr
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
