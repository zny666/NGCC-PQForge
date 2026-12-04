#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
// Preserve reference unsigned wrapping in 32-bit variants and 64-bit in 512.
.macro accum name, wide
.globl \name
\name:
    dup v16.8h, w3
1:
    cmp x2, #8
    b.lo 2f
    ldr q0, [x1], #16
    umull v1.4s, v0.4h, v16.4h
    umull2 v2.4s, v0.8h, v16.8h
.if \wide
    uxtl v3.2d, v1.2s
    uxtl2 v4.2d, v1.4s
    uxtl v5.2d, v2.2s
    uxtl2 v6.2d, v2.4s
    ldp q0, q1, [x0]
    ldp q2, q7, [x0, #32]
    add v3.2d, v3.2d, v0.2d
    add v4.2d, v4.2d, v1.2d
    add v5.2d, v5.2d, v2.2d
    add v6.2d, v6.2d, v7.2d
    stp q3, q4, [x0]
    stp q5, q6, [x0, #32]
    add x0, x0, #64
.else
    ldp q3, q4, [x0]
    add v1.4s, v1.4s, v3.4s
    add v2.4s, v2.4s, v4.4s
    stp q1, q2, [x0], #32
.endif
    sub x2, x2, #8
    b 1b
2:
    cbz x2, 3f
    ldrh w4, [x1], #2
.if \wide
    ldr x5, [x0]
    umaddl x5, w4, w3, x5
    str x5, [x0], #8
.else
    ldr w5, [x0]
    madd w5, w4, w3, w5
    str w5, [x0], #4
.endif
    sub x2, x2, #1
    b 2b
3:
    ret
.endm
accum SYM(pqf_uvw_acc32), 0
accum SYM(pqf_uvw_acc64), 1
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
