#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_frost_dot)
/* Low-half products are exact in Z/(2^16); lengths are public. */
SYM(pqf_frost_dot):
    movi v0.8h, #0
    movi v1.8h, #0
1:
    cmp x2, #16
    b.lo 2f
    ldp q2, q3, [x0], #32
    ldp q4, q5, [x1], #32
    mla v0.8h, v2.8h, v4.8h
    mla v1.8h, v3.8h, v5.8h
    sub x2, x2, #16
    b 1b
2:
    cmp x2, #8
    b.lo 3f
    ldr q2, [x0], #16
    ldr q4, [x1], #16
    mla v0.8h, v2.8h, v4.8h
    sub x2, x2, #8
3:
    add v0.8h, v0.8h, v1.8h
    addv h0, v0.8h
    umov w3, v0.h[0]
    cbz x2, 5f
4:
    ldrh w4, [x0], #2
    ldrh w5, [x1], #2
    madd w3, w4, w5, w3
    subs x2, x2, #1
    b.ne 4b
5:
    and w0, w3, #65535
    ret
.p2align 4
.globl SYM(pqf_frost_axpy)
/* out[n] += row[n] * scalar, including the CC-384 twelve-column tail. */
SYM(pqf_frost_axpy):
    dup v0.8h, w2
1:
    cmp x3, #16
    b.lo 2f
    ldp q1, q2, [x0]
    ldp q3, q4, [x1], #32
    mla v1.8h, v3.8h, v0.8h
    mla v2.8h, v4.8h, v0.8h
    stp q1, q2, [x0], #32
    sub x3, x3, #16
    b 1b
2:
    cmp x3, #8
    b.lo 3f
    ldr q1, [x0]
    ldr q3, [x1], #16
    mla v1.8h, v3.8h, v0.8h
    str q1, [x0], #16
    sub x3, x3, #8
3:
    cbz x3, 5f
4:
    ldrh w4, [x0]
    ldrh w5, [x1], #2
    madd w4, w5, w2, w4
    strh w4, [x0], #2
    subs x3, x3, #1
    b.ne 4b
5:
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
