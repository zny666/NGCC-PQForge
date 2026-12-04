#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4

// For any uint32 product, floor(x*floor(2^32/q)/2^32) is at
// most one below floor(x/q). All corrections are register-only.
.macro reduce p
    umull v26.2d, \p\().2s, v17.2s
    umull2 v27.2d, \p\().4s, v17.4s
    shrn v26.2s, v26.2d, #32
    shrn2 v26.4s, v27.2d, #32
    mls \p\().4s, v26.4s, v16.4s
    cmhs v27.4s, \p\().4s, v16.4s
    and v27.16b, v27.16b, v16.16b
    sub \p\().4s, \p\().4s, v27.4s
.endm

// Public lengths only; exact alias dst==src is supported. No partial overlap.
// mode 0 scale, 1 subtract multiple, 2 add multiple, 3 a*dst-b*src.
.macro row name, mode
.globl \name
\name:
.if \mode == 3
    mov w6, w5
    dup v18.8h, w4
    dup v19.8h, w3
.else
    mov w6, w4
    dup v18.8h, w3
.endif
    cbz x2, 9f
    mov w7, #-1
    udiv w7, w7, w6
    dup v16.4s, w6
    dup v17.4s, w7
1:
    cmp x2, #8
    b.lo 5f
    ldr q0, [x1], #16
.if \mode != 0
    ldr q1, [x0]
.endif
    umull v3.4s, v0.4h, v18.4h
    umull2 v4.4s, v0.8h, v18.8h
    reduce v3
    reduce v4
.if \mode == 3
    umull v5.4s, v1.4h, v19.4h
    umull2 v6.4s, v1.8h, v19.8h
    reduce v5
    reduce v6
.elseif \mode != 0
    uxtl v5.4s, v1.4h
    uxtl2 v6.4s, v1.8h
.endif
.if \mode == 1 || \mode == 3
    sub v3.4s, v5.4s, v3.4s
    sub v4.4s, v6.4s, v4.4s
    sshr v26.4s, v3.4s, #31
    sshr v27.4s, v4.4s, #31
    and v26.16b, v26.16b, v16.16b
    and v27.16b, v27.16b, v16.16b
    add v3.4s, v3.4s, v26.4s
    add v4.4s, v4.4s, v27.4s
.elseif \mode == 2
    add v3.4s, v3.4s, v5.4s
    add v4.4s, v4.4s, v6.4s
    cmhs v26.4s, v3.4s, v16.4s
    cmhs v27.4s, v4.4s, v16.4s
    and v26.16b, v26.16b, v16.16b
    and v27.16b, v27.16b, v16.16b
    sub v3.4s, v3.4s, v26.4s
    sub v4.4s, v4.4s, v27.4s
.endif
    xtn v7.4h, v3.4s
    xtn2 v7.8h, v4.4s
    str q7, [x0], #16
    sub x2, x2, #8
    b 1b
5:
    cbz x2, 9f
    ldrh w9, [x1], #2
.if \mode == 3
    mul w9, w9, w4
.else
    mul w9, w9, w3
.endif
    udiv w10, w9, w6
    msub w9, w10, w6, w9
.if \mode != 0
    ldrh w11, [x0]
.if \mode == 3
    mul w11, w11, w3
    udiv w10, w11, w6
    msub w11, w10, w6, w11
.endif
.if \mode == 2
    add w9, w11, w9
    sub w10, w9, w6
    cmp w9, w6
    csel w9, w10, w9, hs
.else
    subs w9, w11, w9
    add w10, w9, w6
    csel w9, w10, w9, mi
.endif
.endif
    strh w9, [x0], #2
    sub x2, x2, #1
    b 5b
9:
    ret
.endm
row SYM(pqf_uvw_scale), 0
row SYM(pqf_uvw_submul), 1
row SYM(pqf_uvw_addmul), 2
row SYM(pqf_uvw_combine), 3

.globl SYM(pqf_uvw_dot)
SYM(pqf_uvw_dot):
    movi v16.2d, #0
    movi v17.2d, #0
    mov x4, #0
1:
    cmp x2, #8
    b.lo 2f
    ldr q0, [x0], #16
    ldr q1, [x1], #16
    umull v2.4s, v0.4h, v1.4h
    umull2 v3.4s, v0.8h, v1.8h
    uadalp v16.2d, v2.4s
    uadalp v17.2d, v3.4s
    sub x2, x2, #8
    b 1b
2:
    cbz x2, 3f
    ldrh w5, [x0], #2
    ldrh w6, [x1], #2
    umaddl x4, w5, w6, x4
    sub x2, x2, #1
    b 2b
3:
    add v16.2d, v16.2d, v17.2d
    mov x5, v16.d[0]
    mov x6, v16.d[1]
    add x4, x4, x5
    add x4, x4, x6
    uxtw x3, w3
    udiv x5, x4, x3
    msub x0, x5, x3, x4
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
