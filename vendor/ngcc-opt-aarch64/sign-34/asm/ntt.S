/* Canonical 31-bit Montgomery NTT. No secret-dependent addresses or branches. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4

/* v30=q, v31=-1/q mod 2^32; operands and result are canonical residues.
 * z + m*q < 3*2^62, hence UMLAL cannot overflow its 64-bit lanes.
 * All scratch registers are caller-saved on both Darwin and AAPCS64.
 */
.macro MONT dst, a, b
    umull v16.2d, \a\().2s, \b\().2s
    umull2 v17.2d, \a\().4s, \b\().4s
    mul v18.4s, \a\().4s, \b\().4s
    mul v18.4s, v18.4s, v31.4s
    umlal v16.2d, v18.2s, v30.2s
    umlal2 v17.2d, v18.4s, v30.4s
    uzp2 \dst\().4s, v16.4s, v17.4s
    sub \dst\().4s, \dst\().4s, v30.4s
    sshr v19.4s, \dst\().4s, #31
    and v19.16b, v19.16b, v30.16b
    add \dst\().4s, \dst\().4s, v19.4s
.endm

.macro ADDMOD dst, a, b
    add \dst\().4s, \a\().4s, \b\().4s
    sub \dst\().4s, \dst\().4s, v30.4s
    sshr v20.4s, \dst\().4s, #31
    and v20.16b, v20.16b, v30.16b
    add \dst\().4s, \dst\().4s, v20.4s
.endm

.macro SUBMOD dst, a, b
    sub \dst\().4s, \a\().4s, \b\().4s
    sshr v20.4s, \dst\().4s, #31
    and v20.16b, v20.16b, v30.16b
    add \dst\().4s, \dst\().4s, v20.4s
.endm

.macro BUTTERFLY lo, hi, a, b, inverse
.if \inverse
    ADDMOD \lo, \a, \b
    SUBMOD \hi, \a, \b
    MONT \hi, \hi, v28
.else
    MONT \hi, \b, v28
    ADDMOD \lo, \a, \hi
    SUBMOD \hi, \a, \hi
.endif
.endm

/* w3=q, w4=q0i; scalar fallback only for public transform sizes < 16. */
.macro SMONT
    umull x15, w13, w14
    mul w16, w15, w4
    umaddl x15, w16, w3, x15
    lsr x15, x15, #32
    sub w13, w15, w3
    and w17, w3, w13, asr #31
    add w13, w13, w17
.endm

/* x0=a, x1=original root table, w2=logn, w3=q, w4=q0i.
 * Inverse additionally takes w5=R/n mod q.
 */
.macro TRANSFORM name, inverse
.globl \name
.p2align 4
\name:
    dup v30.4s, w3
    dup v31.4s, w4
    mov w8, #1
    lsl w8, w8, w2
.if \inverse
    dup v29.4s, w5
    lsr w6, w8, #1
    mov w7, #1
    cbz w2, 90f
.else
    cbz w2, 99f
    mov w6, #1
    lsr w7, w8, #1
.endif
10:
.if \inverse
    cmp w6, #1
    b.eq 85f
.endif
    add x9, x1, w6, uxtw #2
    mov x10, x0
    mov w8, w6
    cmp w7, #4
    b.lo 30f
20:
    ld1r {v28.4s}, [x9], #4
    add x11, x10, w7, uxtw #2
    mov w12, w7
21:
    ldr q0, [x10]
    ldr q2, [x11]
    BUTTERFLY v4, v6, v0, v2, \inverse
    str q4, [x10], #16
    str q6, [x11], #16
    subs w12, w12, #4
    b.ne 21b
    mov x10, x11
    subs w8, w8, #1
    b.ne 20b
    b 80f
30:
    cmp w6, #4
    b.lo 60f
    cmp w7, #1
    b.eq 50f
/* ht=2: transpose four adjacent groups without gather or secret indexing. */
40:
    ldr q28, [x9], #16
    ld4 {v0.4s, v1.4s, v2.4s, v3.4s}, [x10]
    BUTTERFLY v4, v6, v0, v2, \inverse
    BUTTERFLY v5, v7, v1, v3, \inverse
    st4 {v4.4s, v5.4s, v6.4s, v7.4s}, [x10], #64
    subs w8, w8, #4
    b.ne 40b
    b 80f
/* ht=1: one root per adjacent pair, four butterflies per iteration. */
50:
    ldr q28, [x9], #16
    ld2 {v0.4s, v1.4s}, [x10]
    BUTTERFLY v4, v5, v0, v1, \inverse
    st2 {v4.4s, v5.4s}, [x10], #32
    subs w8, w8, #4
    b.ne 50b
    b 80f
60:
    ldr w14, [x9], #4
    add x11, x10, w7, uxtw #2
    mov w2, w7
61:
    ldr w8, [x10]
    ldr w13, [x11]
.if \inverse
    add w12, w8, w13
    sub w12, w12, w3
    and w17, w3, w12, asr #31
    add w12, w12, w17
    sub w13, w8, w13
    and w17, w3, w13, asr #31
    add w13, w13, w17
    str w12, [x10], #4
    SMONT
    str w13, [x11], #4
.else
    SMONT
    add w12, w8, w13
    sub w12, w12, w3
    and w17, w3, w12, asr #31
    add w12, w12, w17
    sub w13, w8, w13
    and w17, w3, w13, asr #31
    add w13, w13, w17
    str w12, [x10], #4
    str w13, [x11], #4
.endif
    subs w2, w2, #1
    b.ne 61b
    mov x10, x11
    add x12, x1, w6, uxtw #3
    cmp x9, x12
    b.lo 60b
80:
.if \inverse
    lsl w7, w7, #1
    lsr w6, w6, #1
    cbnz w6, 10b
    b 99f
/* Fuse the last inverse stage with normalization. The scaled twiddle is
 * MONT(root[1], R/n); canonical reduction makes this bit-exact to two passes.
 */
85:
    ldr w14, [x1, #4]
    mov w13, w5
    SMONT
    dup v28.4s, w13
    mov w2, w13
    mov x10, x0
    add x11, x0, w7, uxtw #2
    cmp w7, #4
    b.lo 87f
    mov w12, w7
86:
    ldr q0, [x10]
    ldr q1, [x11]
    ADDMOD v4, v0, v1
    SUBMOD v6, v0, v1
    MONT v4, v4, v29
    MONT v6, v6, v28
    str q4, [x10], #16
    str q6, [x11], #16
    subs w12, w12, #4
    b.ne 86b
    b 99f
87:
    mov w14, w2
    ldr w8, [x10]
    ldr w13, [x11]
    add w12, w8, w13
    sub w12, w12, w3
    and w17, w3, w12, asr #31
    add w12, w12, w17
    sub w13, w8, w13
    and w17, w3, w13, asr #31
    add w13, w13, w17
    SMONT
    str w13, [x11], #4
    mov w13, w12
    mov w14, w5
    SMONT
    str w13, [x10], #4
    subs w7, w7, #1
    b.ne 87b
    b 99f
90:
    /* logn=0: no butterflies, but normalization still has to be applied. */
    mov w14, w5
    ldr w13, [x0]
    SMONT
    str w13, [x0]
.else
    lsl w6, w6, #1
    lsr w7, w7, #1
    cbnz w7, 10b
.endif
99:
    ret
.endm

TRANSFORM SYM(yy_ntt_forward), 0
TRANSFORM SYM(yy_ntt_inverse), 1

/* x0=out, x1=a, x2=b, w3=count (positive multiple of 4), w4=q, w5=q0i. */
.globl SYM(yy_ntt_mul)
.p2align 4
SYM(yy_ntt_mul):
    dup v30.4s, w4
    dup v31.4s, w5
1:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    MONT v4, v0, v1
    str q4, [x0], #16
    subs w3, w3, #4
    b.ne 1b
    ret

/* Same ABI as yy_ntt_mul, plus w6=R^2. All inputs load before any store. */
.globl SYM(yy_ntt_mul_normal)
.p2align 4
SYM(yy_ntt_mul_normal):
    dup v30.4s, w4
    dup v31.4s, w5
    dup v29.4s, w6
1:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    MONT v4, v0, v29
    MONT v5, v4, v1
    str q5, [x0], #16
    subs w3, w3, #4
    b.ne 1b
    ret

/* x0=out, x1=a0, x2=b0, x3=a1, x4=b1, w5=count, w6=q, w7=q0i. */
.globl SYM(yy_ntt_muladd)
.p2align 4
SYM(yy_ntt_muladd):
    dup v30.4s, w6
    dup v31.4s, w7
1:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    ldr q2, [x3], #16
    ldr q3, [x4], #16
    MONT v4, v0, v1
    MONT v5, v2, v3
    ADDMOD v6, v4, v5
    str q6, [x0], #16
    subs w5, w5, #4
    b.ne 1b
    ret

/* x0=a, w1=count (positive multiple of 4), w2=factor, w3=q, w4=q0i. */
.globl SYM(yy_ntt_scale)
.p2align 4
SYM(yy_ntt_scale):
    dup v29.4s, w2
    dup v30.4s, w3
    dup v31.4s, w4
1:
    ldr q0, [x0]
    MONT v4, v0, v29
    str q4, [x0], #16
    subs w1, w1, #4
    b.ne 1b
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
