#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4

/* Unsigned radix-2^18 Montgomery arithmetic, with uint32_t wraparound. */
.macro mont dst, a, b
    mul \dst\().4s, \a\().4s, \b\().4s
    mul v30.4s, \dst\().4s, v25.4s
    and v30.16b, v30.16b, v27.16b
    mla \dst\().4s, v30.4s, v24.4s
    ushr \dst\().4s, \dst\().4s, #18
.endm
.macro barrett dst
    and \dst\().16b, \dst\().16b, v29.16b
    mul v31.4s, \dst\().4s, v26.4s
    ushr v31.4s, v31.4s, #16
    mls \dst\().4s, v31.4s, v24.4s
.endm
.macro freeze dst
    barrett \dst
    cmhs v31.4s, \dst\().4s, v24.4s
    and v31.16b, v31.16b, v24.16b
    sub \dst\().4s, \dst\().4s, v31.4s
.endm

/* r, stage twiddles, inverse scales, n, q, qinv, Barrett multiplier, inverse. */
.globl SYM(pqf_rudra_ntt)
SYM(pqf_rudra_ntt):
    dup v24.4s, w4
    dup v25.4s, w5
    dup v26.4s, w6
    mov w8, #0x3ffff
    dup v27.4s, w8
    mov w15, #0xffff
    dup v29.4s, w15
    add v28.4s, v24.4s, v24.4s
    lsr w9, w3, #1
    cbnz w7, 1f
    add x1, x1, #2
    b 2f
1:
    mov w9, #1
2:
    mov w10, #0
    mov x16, x1
3:
    ldrh w13, [x16], #2
    cbnz w7, 4f
    mov x1, x16
4:
    dup v23.4s, w13
    add x11, x0, x10, lsl #1
    add x12, x11, x9, lsl #1
    mov w14, w9
    cmp w9, #4
    b.lo 8f
5:
    ldr d0, [x11]
    ldr d1, [x12]
    uxtl v0.4s, v0.4h
    uxtl v1.4s, v1.4h
    cbnz w7, 6f
    mont v2, v1, v23
    add v1.4s, v0.4s, v28.4s
    sub v1.4s, v1.4s, v2.4s
    add v0.4s, v0.4s, v2.4s
    barrett v0
    barrett v1
    b 7f
6:
    add v2.4s, v0.4s, v28.4s
    sub v2.4s, v2.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    barrett v0
    mont v1, v2, v23
7:
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x11], #8
    str d1, [x12], #8
    subs w14, w14, #4
    b.ne 5b
    b 11f
8:
    ldrh w15, [x11]
    ldrh w17, [x12]
    cbnz w7, 9f
    mul w17, w17, w13
    mul w16, w17, w5
    and w16, w16, #0x3ffff
    madd w17, w16, w4, w17
    lsr w17, w17, #18
    add w16, w15, w4, lsl #1
    sub w16, w16, w17
    add w15, w15, w17
    uxth w15, w15
    uxth w16, w16
    mul w17, w15, w6
    lsr w17, w17, #16
    msub w15, w17, w4, w15
    mul w17, w16, w6
    lsr w17, w17, #16
    msub w17, w17, w4, w16
    b 10f
9:
    add w16, w15, w4, lsl #1
    sub w16, w16, w17
    add w15, w15, w17
    uxth w15, w15
    mul w17, w15, w6
    lsr w17, w17, #16
    msub w15, w17, w4, w15
    mul w17, w16, w13
    mul w16, w17, w5
    and w16, w16, #0x3ffff
    madd w17, w16, w4, w17
    lsr w17, w17, #18
10:
    strh w15, [x11], #2
    strh w17, [x12], #2
    subs w14, w14, #1
    b.ne 8b
11:
    /* Scalar work uses x16; reconstruct the next inverse table address. */
    add w10, w10, w9, lsl #1
    cbnz w7, 111f
    mov x16, x1
    b 12f
111:
    udiv w15, w10, w9
    add x16, x1, x15
12:
    cmp w10, w3
    b.lo 3b
    cbnz w7, 13f
    lsr w9, w9, #1
    cbnz w9, 2b
    b 15f
13:
    lsl w9, w9, #1
    cmp w9, w3
    b.lo 2b
14:
    ldr d0, [x0]
    ldr d1, [x2], #8
    uxtl v0.4s, v0.4h
    uxtl v1.4s, v1.4h
    mont v0, v0, v1
    freeze v0
    xtn v0.4h, v0.4s
    str d0, [x0], #8
    subs w3, w3, #4
    b.ne 14b
    ret
15:
    ldr d0, [x0]
    uxtl v0.4s, v0.4h
    freeze v0
    xtn v0.4h, v0.4s
    str d0, [x0], #8
    subs w3, w3, #4
    b.ne 15b
    ret

/* Four coefficients of the matrix/vector product, retaining per-term reduction. */
.p2align 4
.globl SYM(pqf_rudra_dot)
SYM(pqf_rudra_dot):
    dup v24.4s, w5
    dup v25.4s, w6
    dup v28.4s, w7
    mov w8, #19
    cmp w5, #3329
    mov w15, #8
    csel w8, w8, w15, eq
    dup v26.4s, w8
    mov w8, #0x3ffff
    dup v27.4s, w8
    mov w8, #0xffff
    dup v29.4s, w8
    lsl w9, w3, #1
    mov w10, #0
16:
    add x11, x1, x10
    add x12, x2, x10
    mov w13, w4
    movi v16.4s, #0
17:
    ldr d0, [x11]
    ldr d1, [x12]
    uxtl v0.4s, v0.4h
    uxtl v1.4s, v1.4h
    mont v2, v1, v28
    mont v3, v0, v2
    add v16.4s, v16.4s, v3.4s
    /* The first term is not Barrett-reduced in the reference. */
    cmp w13, w4
    b.eq 18f
    barrett v16
18:
    add x11, x11, x9
    add x12, x12, x9
    subs w13, w13, #1
    b.ne 17b
    xtn v16.4h, v16.4s
    str d16, [x0], #8
    add w10, w10, #8
    cmp w10, w9
    b.lo 16b
    ret
.p2align 4
.globl SYM(pqf_rudra_poly)
SYM(pqf_rudra_poly):
    dup v24.4s, w4
    dup v25.4s, w5
    dup v28.4s, w6
    mov w8, #19
    cmp w4, #3329
    mov w15, #8
    csel w8, w8, w15, eq
    dup v26.4s, w8
    mov w8, #0x3ffff
    dup v27.4s, w8
    mov w8, #0xffff
    dup v29.4s, w8
    add v23.4s, v24.4s, v24.4s
    add v23.4s, v23.4s, v24.4s
19:
    ldr d0, [x1], #8
    uxtl v0.4s, v0.4h
    cbz w7, 24f
    cmp w7, #3
    b.eq 23f
    ldr d1, [x2], #8
    uxtl v1.4s, v1.4h
    cmp w7, #1
    b.eq 21f
    cmp w7, #2
    b.eq 22f
    mont v2, v1, v28
    mont v0, v0, v2
    b 24f
21:
    add v0.4s, v0.4s, v1.4s
    b 24f
22:
    add v0.4s, v0.4s, v23.4s
    sub v0.4s, v0.4s, v1.4s
    b 24f
23:
    mont v0, v0, v28
24:
    barrett v0
    xtn v0.4h, v0.4s
    str d0, [x0], #8
    subs w3, w3, #4
    b.ne 19b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
