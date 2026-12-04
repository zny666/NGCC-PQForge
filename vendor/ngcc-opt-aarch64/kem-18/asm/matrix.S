/* Signed strided matrix dot, exact per-output source store ordering.
 * x0=A row, x1=B column, x2=count, x3=stride in halfwords.
 * Four signed-wide lanes; a horizontal wrapping sum before reduction.
 * Tail loads never touch another row or read past either input. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
#include "reduce.inc"
.text
.p2align 4
.globl SYM(pqf_loong_dot)
SYM(pqf_loong_dot):
    lsl x3, x3, #1
    movi v2.4s, #0
    cmp x2, #4
    b.lo 2f
1:
    ldr d0, [x0], #8
    ld1 {v1.h}[0], [x1], x3
    ld1 {v1.h}[1], [x1], x3
    ld1 {v1.h}[2], [x1], x3
    ld1 {v1.h}[3], [x1], x3
    smlal v2.4s, v0.4h, v1.4h
    sub x2, x2, #4
    cmp x2, #4
    b.hs 1b
2:
    addv s2, v2.4s
    mov w4, v2.s[0]
    cbz x2, 4f
3:
    ldrsh w5, [x0], #2
    ldrsh w6, [x1]
    add x1, x1, x3
    madd w4, w5, w6, w4
    subs x2, x2, #1
    b.ne 3b
4:
    mov w0, w4
    loong_reduce1
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
