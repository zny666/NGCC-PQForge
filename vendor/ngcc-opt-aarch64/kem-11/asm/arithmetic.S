#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4

/* Exact signed radix-2^16 reduction; v24=q, v25=qinv. */
.macro mont dst, a, b
    mul \dst\().4s, \a\().4s, \b\().4s
    mul v30.4s, \dst\().4s, v25.4s
    shl v30.4s, v30.4s, #16
    sshr v30.4s, v30.4s, #16
    mls \dst\().4s, v30.4s, v24.4s
    sshr \dst\().4s, \dst\().4s, #16
.endm

/* Reference barrett_reduce takes int16_t, including narrowing at entry. */
.macro barrett dst
    shl \dst\().4s, \dst\().4s, #16
    sshr \dst\().4s, \dst\().4s, #16
    mul v31.4s, \dst\().4s, v26.4s
    add v31.4s, v31.4s, v27.4s
    sshr v31.4s, v31.4s, #26
    mls \dst\().4s, v31.4s, v24.4s
.endm

.globl SYM(pqf_compass_ntt)
SYM(pqf_compass_ntt):
    dup v24.4s, w3
    dup v25.4s, w4
    dup v26.4s, w5
    mov w8, #0x2000000
    dup v27.4s, w8
    lsr w9, w2, #1
    cbz w6, 1f
    sub w13, w2, #2
    add x1, x1, x13
    mov w9, #2
    b 2f
1:
    add x1, x1, #2
2:
    mov w10, #0
3:
    ldrsh w13, [x1]
    cbz w6, 4f
    sub x1, x1, #2
    b 5f
4:
    add x1, x1, #2
5:
    dup v28.4s, w13
    add x11, x0, x10, lsl #1
    add x12, x11, x9, lsl #1
    mov w14, w9
    cmp w9, #4
    b.lo 9f
6:
    ldr d0, [x11]
    ldr d1, [x12]
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    cbnz w6, 7f
    mont v2, v1, v28
    sub v1.4s, v0.4s, v2.4s
    add v0.4s, v0.4s, v2.4s
    cmp w3, #3329
    b.eq 8f
    barrett v0
    barrett v1
    b 8f
7:
    sub v2.4s, v1.4s, v0.4s
    add v0.4s, v0.4s, v1.4s
    barrett v0
    shl v2.4s, v2.4s, #16
    sshr v2.4s, v2.4s, #16
    cmp w3, #3329
    b.eq 71f
    barrett v2
71:
    mont v1, v2, v28
8:
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x11], #8
    str d1, [x12], #8
    subs w14, w14, #4
    b.ne 6b
    b 12f
/* Two-coefficient final/initial stage, with the same narrowing semantics. */
9:
    ldrsh w15, [x11]
    ldrsh w16, [x12]
    cbnz w6, 10f
    mul w16, w16, w13
    mul w17, w16, w4
    sxth w17, w17
    msub w16, w17, w3, w16
    asr w16, w16, #16
    sub w17, w15, w16
    add w15, w15, w16
    cmp w3, #3329
    b.eq 11f
    sxth w15, w15
    sxth w17, w17
    mul w16, w15, w5
    add w16, w16, w8
    asr w16, w16, #26
    msub w15, w16, w3, w15
    mul w16, w17, w5
    add w16, w16, w8
    asr w16, w16, #26
    msub w17, w16, w3, w17
    b 11f
10:
    sub w17, w16, w15
    add w15, w15, w16
    sxth w15, w15
    sxth w17, w17
    mul w16, w15, w5
    add w16, w16, w8
    asr w16, w16, #26
    msub w15, w16, w3, w15
    cmp w3, #3329
    b.eq 101f
    mul w16, w17, w5
    add w16, w16, w8
    asr w16, w16, #26
    msub w17, w16, w3, w17
101:
    mul w17, w17, w13
    mul w16, w17, w4
    sxth w16, w16
    msub w17, w16, w3, w17
    asr w17, w17, #16
11:
    strh w15, [x11], #2
    strh w17, [x12], #2
    subs w14, w14, #1
    b.ne 9b
12:
    add w10, w10, w9, lsl #1
    cmp w10, w2
    b.lo 3b
    cbnz w6, 13f
    lsr w9, w9, #1
    cmp w9, #2
    b.hs 2b
    ret
13:
    lsl w9, w9, #1
    lsr w15, w2, #1
    cmp w9, w15
    b.ls 2b
    dup v28.4s, w7
14:
    ldr d0, [x0]
    sxtl v0.4s, v0.4h
    mont v1, v0, v28
    xtn v1.4h, v1.4s
    str d1, [x0], #8
    subs w2, w2, #4
    b.ne 14b
    ret

/* Four quadratic products, deinterleaved in registers, per iteration. */
.p2align 4
.globl SYM(pqf_compass_basemul)
SYM(pqf_compass_basemul):
    dup v24.4s, w5
    dup v25.4s, w6
15:
    ld2 {v0.4h, v1.4h}, [x1], #16
    ld2 {v2.4h, v3.4h}, [x2], #16
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sxtl v2.4s, v2.4h
    sxtl v3.4s, v3.4h
    ldr s28, [x3], #4
    neg v29.4h, v28.4h
    zip1 v28.4h, v28.4h, v29.4h
    sxtl v28.4s, v28.4h
    mont v4, v1, v3
    mont v4, v4, v28
    mont v5, v0, v2
    add v4.4s, v4.4s, v5.4s
    mont v5, v0, v3
    mont v6, v1, v2
    add v5.4s, v5.4s, v6.4s
    xtn v4.4h, v4.4s
    xtn v5.4h, v5.4s
    st2 {v4.4h, v5.4h}, [x0], #16
    subs w4, w4, #8
    b.ne 15b
    ret
.p2align 4
.globl SYM(pqf_compass_poly)
SYM(pqf_compass_poly):
    dup v24.4s, w2
    dup v25.4s, w3
    dup v26.4s, w4
    dup v28.4s, w5
    mov w8, #0x2000000
    dup v27.4s, w8
16:
    ldr d0, [x0]
    sxtl v0.4s, v0.4h
    cbnz w6, 17f
    barrett v0
    b 18f
17:
    mont v0, v0, v28
18:
    xtn v0.4h, v0.4s
    str d0, [x0], #8
    subs w1, w1, #4
    b.ne 16b
    ret
#include "exact16.inc"

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
