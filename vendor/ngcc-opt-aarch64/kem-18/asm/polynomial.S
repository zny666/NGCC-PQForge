/* Signed schoolbook convolution, not a low-halfword Frost MAC.
 * x0=a, x1=b, x2=c, x3=N (12/16/20/24).
 * Each t coefficient wraps at 32 bits exactly as -fwrapv reference builds.
 * No output is stored until every input coefficient has been consumed. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
#include "reduce.inc"
.text
.p2align 4
.globl SYM(pqf_loong_poly_mul)
SYM(pqf_loong_poly_mul):
    sub sp, sp, #192
    movi v0.16b, #0
    mov x4, sp
    mov x5, #12
1:
    str q0, [x4], #16
    subs x5, x5, #1
    b.ne 1b
    mov x4, #0
2:
    ldrsh w5, [x0, x4, lsl #1]
    dup v7.4h, w5
    add x6, sp, x4, lsl #2
    mov x7, x1
    lsr x8, x3, #2
3:
    ldr d0, [x7], #8
    ldr q1, [x6]
    smlal v1.4s, v0.4h, v7.4h
    str q1, [x6], #16
    subs x8, x8, #1
    b.ne 3b
    add x4, x4, #1
    cmp x4, x3
    b.lo 2b
    mov w5, #8191
    dup v6.4s, w5
    mov x4, sp
    add x5, sp, x3, lsl #2
    lsr x6, x3, #2
4:
    ldr q0, [x4], #16
    ldr q1, [x5], #16
    sub v0.4s, v0.4s, v1.4s
    loong_reduce4
    xtn v0.4h, v0.4s
    str d0, [x2], #8
    subs x6, x6, #1
    b.ne 4b
    add sp, sp, #192
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
