#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* Native tower basis: [1,x,y,xy,X,xX,yX,xyX].
 * These scalar circuits operate on both nibbles independently. */
.macro mul2 out, in
    and w12, \in, #0x55555555
    and w13, \in, #0xaaaaaaaa
    lsl w12, w12, #1
    eor w12, w12, w13
    eor \out, w12, w13, lsr #1
.endm
.macro mul4 out, in
    and w14, \in, #0xcccccccc
    lsl w15, \in, #2
    and w15, w15, #0xcccccccc
    eor w15, w15, w14
    lsr w14, w14, #2
    mul2 \out, w14
    eor \out, \out, w15
.endm
.macro basis b0, b1, b2, b3
    mul2 \b1, \b0
    mul4 \b2, \b0
    mul2 \b3, \b2
.endm
/* Build a 16-entry linear map in registers, with public lane masks. */
.macro table out, b0, b1, b2, b3
    dup \out\().16b, \b0
    and \out\().16b, \out\().16b, v24.16b
    dup v20.16b, \b1
    and v20.16b, v20.16b, v25.16b
    eor \out\().16b, \out\().16b, v20.16b
    dup v20.16b, \b2
    and v20.16b, v20.16b, v26.16b
    eor \out\().16b, \out\().16b, v20.16b
    dup v20.16b, \b3
    and v20.16b, v20.16b, v27.16b
    eor \out\().16b, \out\().16b, v20.16b
.endm
.macro masks
    mov x16, #0x0100
    movk x16, #0x0302, lsl #16
    movk x16, #0x0504, lsl #32
    movk x16, #0x0706, lsl #48
    fmov d23, x16
    mov x16, #0x0908
    movk x16, #0x0b0a, lsl #16
    movk x16, #0x0d0c, lsl #32
    movk x16, #0x0f0e, lsl #48
    ins v23.d[1], x16
    movi v20.16b, #1
    cmtst v24.16b, v23.16b, v20.16b
    movi v20.16b, #2
    cmtst v25.16b, v23.16b, v20.16b
    movi v20.16b, #4
    cmtst v26.16b, v23.16b, v20.16b
    movi v20.16b, #8
    cmtst v27.16b, v23.16b, v20.16b
.endm
/* (table[32], scalar). No secret-indexed memory or scalar branches. */
.p2align 4
.globl SYM(pqf_vdoo_table16)
SYM(pqf_vdoo_table16):
    and w4, w1, #15
    basis w4, w5, w6, w7
    masks
    table v0, w4, w5, w6, w7
    shl v1.16b, v0.16b, #4
    stp q0, q1, [x0]
    ret
.p2align 4
.globl SYM(pqf_vdoo_table256)
SYM(pqf_vdoo_table256):
    and w4, w1, #255
    basis w4, w5, w6, w7
    /* X*b = (xy*b_high) + (b_low+b_high)*X. */
    lsr w17, w4, #4
    mul4 w2, w17
    mul2 w2, w2
    eor w3, w4, w17
    and w3, w3, #15
    eor w1, w2, w3, lsl #4
    basis w1, w2, w3, w17
    masks
    table v0, w4, w5, w6, w7
    table v1, w1, w2, w3, w17
    stp q0, q1, [x0]
    ret

/* (dst, src, table[32], byte_count). Exact alias supported;
 * partial overlap is not part of the reference BLAS contract. */
.macro leaf name, high, add
.p2align 4
.globl \name
\name:
    cbz x3, 3f
    ldp q0, q1, [x2]
    movi v2.16b, #15
4:
    cmp x3, #32
    b.lo 1f
    ldp q3, q6, [x1], #32
    and v4.16b, v3.16b, v2.16b
    and v7.16b, v6.16b, v2.16b
    tbl v4.16b, {v0.16b}, v4.16b
    tbl v7.16b, {v0.16b}, v7.16b
.if \high
    ushr v3.16b, v3.16b, #4
    ushr v6.16b, v6.16b, #4
    tbl v3.16b, {v1.16b}, v3.16b
    tbl v6.16b, {v1.16b}, v6.16b
    eor v4.16b, v4.16b, v3.16b
    eor v7.16b, v7.16b, v6.16b
.endif
.if \add
    ldp q3, q6, [x0]
    eor v4.16b, v4.16b, v3.16b
    eor v7.16b, v7.16b, v6.16b
.endif
    stp q4, q7, [x0], #32
    sub x3, x3, #32
    b 4b
1:
    cmp x3, #16
    b.lo 2f
    ldr q3, [x1], #16
    and v4.16b, v3.16b, v2.16b
    tbl v4.16b, {v0.16b}, v4.16b
.if \high
    ushr v3.16b, v3.16b, #4
    tbl v3.16b, {v1.16b}, v3.16b
    eor v4.16b, v4.16b, v3.16b
.endif
.if \add
    ldr q5, [x0]
    eor v4.16b, v4.16b, v5.16b
.endif
    str q4, [x0], #16
    sub x3, x3, #16
    b 1b
2:
    cbz x3, 3f
    ldrb w4, [x1], #1
    dup v3.16b, w4
    and v4.16b, v3.16b, v2.16b
    tbl v4.16b, {v0.16b}, v4.16b
.if \high
    ushr v3.16b, v3.16b, #4
    tbl v3.16b, {v1.16b}, v3.16b
    eor v4.16b, v4.16b, v3.16b
.endif
    umov w4, v4.b[0]
.if \add
    ldrb w5, [x0]
    eor w4, w4, w5
.endif
    strb w4, [x0], #1
    subs x3, x3, #1
    b.ne 2b
3:
    ret
.endm
leaf SYM(pqf_vdoo_madd), 1, 1
leaf SYM(pqf_vdoo_scale), 1, 0
leaf SYM(pqf_vdoo_madd_unpacked16), 0, 1
leaf SYM(pqf_vdoo_scale_unpacked16), 0, 0

/* (dst, src, bytes). Exact alias; no padding-byte accesses. */
.p2align 4
.globl SYM(pqf_vdoo_xor)
SYM(pqf_vdoo_xor):
    cbz x2, 3f
1:
    cmp x2, #32
    b.lo 2f
    ldp q0, q1, [x0]
    ldp q2, q3, [x1], #32
    eor v0.16b, v0.16b, v2.16b
    eor v1.16b, v1.16b, v3.16b
    stp q0, q1, [x0], #32
    sub x2, x2, #32
    b 1b
2:
    cmp x2, #16
    b.lo 4f
    ldr q0, [x0]
    ldr q1, [x1], #16
    eor v0.16b, v0.16b, v1.16b
    str q0, [x0], #16
    sub x2, x2, #16
4:
    cbz x2, 3f
    ldrb w3, [x0]
    ldrb w4, [x1], #1
    eor w3, w3, w4
    strb w3, [x0], #1
    subs x2, x2, #1
    b.ne 4b
3:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
