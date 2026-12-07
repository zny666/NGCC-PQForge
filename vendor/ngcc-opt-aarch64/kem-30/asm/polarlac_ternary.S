#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
/* (out, input, coefficient_count), count is a positive multiple of 16.
 * Fourteen bytes yield sixteen seven-bit samples in submitted order. */
.globl SYM(pqf_polarlac_ternary16)
SYM(pqf_polarlac_ternary16):
#ifdef __APPLE__
    adrp x3, Lindices@PAGE
    add x3, x3, Lindices@PAGEOFF
#else
    adrp x3, Lindices
    add x3, x3, :lo12:Lindices
#endif
    ldp q16, q17, [x3]
    movi v18.16b, #127
    movi v19.16b, #11
    movi v20.16b, #116
    movi v21.16b, #1
Lsample:
    /* Overlapping eight-byte loads stay inside the exact fourteen bytes. */
    ldr d0, [x1]
    ldr d1, [x1, #6]
    ext v1.16b, v1.16b, v1.16b, #2
    ins v0.d[1], v1.d[0]
    add x1, x1, #14
    tbl v0.16b, {v0.16b}, v16.16b
    ushr v2.16b, v0.16b, #7
    ushl v2.16b, v2.16b, v17.16b
    uaddlv h3, v2.8b
    ext v2.16b, v2.16b, v2.16b, #8
    uaddlv h4, v2.8b
    umov w3, v3.h[0]
    umov w4, v4.h[0]
    ins v0.b[7], w3
    ins v0.b[15], w4
    and v0.16b, v0.16b, v18.16b
    cmhi v2.16b, v19.16b, v0.16b
    cmhi v3.16b, v0.16b, v20.16b
    and v2.16b, v2.16b, v21.16b
    and v3.16b, v3.16b, v21.16b
    sub v0.16b, v3.16b, v2.16b
    sshll v1.8h, v0.8b, #0
    sshll2 v2.8h, v0.16b, #0
    stp q1, q2, [x0], #32
    subs x2, x2, #16
    b.ne Lsample
    ret
.p2align 4
Lindices:
    .byte 0,1,2,3,4,5,6,16,7,8,9,10,11,12,13,16
    .byte 6,5,4,3,2,1,0,0,6,5,4,3,2,1,0,0
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
