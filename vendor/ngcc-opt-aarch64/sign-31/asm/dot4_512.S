#if defined(__APPLE__)
#define DOT4 _pqf_tsuov512_dot4
#else
#define DOT4 pqf_tsuov512_dot4
#endif
    .text
    .p2align 2
    .globl DOT4
#if !defined(__APPLE__)
    .type DOT4, %function
#endif
// TSUOV512 uses 224-byte padded planes. x0..x3 inputs, x4 length,
// x5 nonoverlapping four-word output. Unsigned sums retain uint32 wrap.
DOT4:
    movi v16.4s, #0
    movi v17.4s, #0
    movi v18.4s, #0
    movi v19.4s, #0
    cmp x4, #16
    b.lo 2f
1:
    ld1 {v0.16b}, [x0], #16
    ld1 {v1.16b}, [x1], #16
    ld1 {v2.16b}, [x2], #16
    ld1 {v3.16b}, [x3], #16
    umull v4.8h, v0.8b, v2.8b
    umull v5.8h, v1.8b, v3.8b
    umull v6.8h, v0.8b, v3.8b
    umull v7.8h, v1.8b, v2.8b
    uadalp v16.4s, v4.8h
    uadalp v17.4s, v5.8h
    uadalp v18.4s, v6.8h
    uadalp v19.4s, v7.8h
    umull2 v4.8h, v0.16b, v2.16b
    umull2 v5.8h, v1.16b, v3.16b
    umull2 v6.8h, v0.16b, v3.16b
    umull2 v7.8h, v1.16b, v2.16b
    uadalp v16.4s, v4.8h
    uadalp v17.4s, v5.8h
    uadalp v18.4s, v6.8h
    uadalp v19.4s, v7.8h
    sub x4, x4, #16
    cmp x4, #16
    b.hs 1b
2:
    addv s16, v16.4s
    addv s17, v17.4s
    addv s18, v18.4s
    addv s19, v19.4s
    fmov w6, s16
    fmov w7, s17
    fmov w8, s18
    fmov w9, s19
    cbz x4, 4f
3:
    ldrb w10, [x0], #1
    ldrb w11, [x1], #1
    ldrb w12, [x2], #1
    ldrb w13, [x3], #1
    madd w6, w10, w12, w6
    madd w7, w11, w13, w7
    madd w8, w10, w13, w8
    madd w9, w11, w12, w9
    subs x4, x4, #1
    b.ne 3b
4:
    stp w6, w7, [x5]
    stp w8, w9, [x5, #8]
    ret
#if !defined(__APPLE__)
    .size DOT4, .-DOT4
    .section .note.GNU-stack,"",%progbits
#endif
